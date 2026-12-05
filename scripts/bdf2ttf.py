#!/usr/bin/env python3
"""bdf2ttf.py - Build outline .ttf fonts (primarily for Windows) directly from the
original X.Org Adobe Courier BDF bitmap fonts.

Neither GDI (Notepad++) nor DirectWrite (Windows Terminal, VS Code) reliably
renders embedded bitmap strikes on Windows: they prefer the (empty) glyf
outlines and draw nothing. The robust solution is to turn every black pixel of
the bitmap into a real outline rectangle. The result is an ordinary outline
font that every Windows application renders, and at the matching size it looks
pixel-identical to the original bitmap.

This script builds, for each pixel size and style, one outline .ttf without
FontForge:

  1. Reads the black pixels and metrics from the X.Org BDF sources.
  2. Emits, for every glyph, one filled rectangle per horizontal run of black
     pixels into the glyf table (real outlines).
  3. Rescales unitsPerEm to 2048 (a power of two) so Windows GDI accepts the
     file, scaling all metrics accordingly.
  4. Appends the pixel size to the family name (e.g.
     "Adobe Courier (TTF) 14px") so the 11 sizes do not collide as Windows
     font files, and gives every file a unique PostScript name (e.g.
     "AdobeCourierTTF14px-BoldOblique") as required by macOS.
  5. Marks the font as monospaced, fixes the italic/bold style bits, and adds a
     gasp table requesting grid-fitting.

A small set of OpenType table values (OS/2, post, PCLT and parts of the name
table) cannot be derived from the BDF data alone. Those are captured in
fontforge_tables.py and reused here, so the build is fully reproducible.
Everything else is reconstructed from the BDF bitmaps.

Usage:

    python3 bdf2ttf.py                 # build all 44 fonts into ../fonts
    python3 bdf2ttf.py --out DIR       # write .ttf files to DIR
    python3 bdf2ttf.py --sources DIR   # BDF source root (default ../sources)

Requires Python 3 with fontTools and bdflib (see ../requirements.txt).
"""

from __future__ import annotations

import argparse
import base64
import calendar
import datetime
import os
import sys
from pathlib import Path

import bdflib.reader
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.ttGlyphPen import TTGlyphPen

from fontforge_tables import CAPTURED
from glyph_names import glyph_name_for
from lsb_exceptions import LSB_EXCEPTIONS

SCRIPT_DIR = Path(__file__).resolve().parent

TARGET_UPEM = 2048
# Font units per bitmap pixel in the intermediate (pre-rescale) coordinate
# space, i.e. unitsPerEm = pixel_size * 200.
UNITS_PER_PIXEL = 200

# Default font timestamp for reproducible builds, given as a human-readable
# UTC date/time and converted to seconds since the Unix epoch below. It can be
# overridden with --timestamp or the SOURCE_DATE_EPOCH environment variable.
DEFAULT_TIMESTAMP_UTC = "2026-10-14 00:00:00"
DEFAULT_TIMESTAMP = calendar.timegm(
    datetime.datetime.strptime(DEFAULT_TIMESTAMP_UTC, "%Y-%m-%d %H:%M:%S").timetuple()
)

# Offset between the OpenType epoch (1904-01-01) and the Unix epoch
# (1970-01-01), in seconds.
MAC_EPOCH_OFFSET = 2082844800

# Maps every output pixel size to its BDF source: (dpi directory, basename).
# The pixel size is taken from the BDF PIXEL_SIZE field, not the file name.
# courX NN is named by point size at a given DPI; the resulting pixel heights
# differ between the 75dpi and 100dpi sets, which together supply all 11 sizes.
STYLE_PREFIX = {
    "Regular": "courR",
    "Bold": "courB",
    "Oblique": "courO",
    "BoldOblique": "courBO",
}

# pixel size -> (dpi dir, point-size token used in the BDF file name)
PIXEL_SOURCE = {
    8: ("adobe-75dpi", "08"),
    10: ("adobe-75dpi", "10"),
    11: ("adobe-100dpi", "08"),
    12: ("adobe-75dpi", "12"),
    14: ("adobe-75dpi", "14"),
    17: ("adobe-100dpi", "12"),
    18: ("adobe-75dpi", "18"),
    20: ("adobe-100dpi", "14"),
    24: ("adobe-75dpi", "24"),
    25: ("adobe-100dpi", "18"),
    34: ("adobe-100dpi", "24"),
}

STYLES = ["Regular", "Bold", "Oblique", "BoldOblique"]


def bdf_path(sources: Path, px: int, style: str) -> Path:
    dpi_dir, token = PIXEL_SOURCE[px]
    name = STYLE_PREFIX[style] + token + ".bdf"
    return sources / dpi_dir / name


def read_bdf_glyphs(path: Path):
    """Return (font, {codepoint: glyph}) from a BDF file."""
    with open(path, "rb") as fh:
        font = bdflib.reader.read_bdf(fh)
    glyphs = {}
    notdef = None
    for g in font.glyphs:
        # Codepoint 0 is the BDF default/undefined char. It becomes the .notdef
        # glyph and is not placed in the cmap; everything else is mapped.
        if g.codepoint == 0:
            notdef = g
        elif g.codepoint > 0:
            glyphs[g.codepoint] = g
    return font, glyphs, notdef


def bdf_rows(glyph):
    """Return (w, h, bearingX, bearingY, rows) for a BDF glyph.

    rows is a list of bit lists, top row first. bearingY is the y coordinate of
    the top edge above the baseline (bbH + bbY in BDF terms).
    """
    w, h = glyph.bbW, glyph.bbH
    bx = glyph.bbX
    by = glyph.bbH + glyph.bbY
    rows = []
    # bdflib stores rows bottom-to-top; reverse to get top-first.
    for row in reversed(glyph.data):
        rows.append([(row >> (w - 1 - c)) & 1 for c in range(w)])
    return w, h, bx, by, rows


def first_black_column(glyph):
    """Return the index of the left-most column containing a black pixel, or
    None if the bitmap is empty."""
    w = glyph.bbW
    minc = None
    for row in glyph.data:
        for c in range(w):
            if (row >> (w - 1 - c)) & 1:
                if minc is None or c < minc:
                    minc = c
                break
    return minc


def build_pixel_outline(glyph, px_unit):
    """Build a glyf Glyph of one rectangle per run of black pixels.

    px_unit = font units per bitmap pixel. Returns a Glyph, or None if empty.
    """
    w, h, bx, by, rows = bdf_rows(glyph)
    if not w or not h:
        return None

    pen = TTGlyphPen(None)
    any_pixel = False
    for row in range(h):
        rb = rows[row]
        y_top = (by - row) * px_unit
        y_bot = y_top - px_unit
        col = 0
        while col < w:
            if rb[col]:
                start = col
                while col < w and rb[col]:
                    col += 1
                x0 = (bx + start) * px_unit
                x1 = (bx + col) * px_unit
                # Clockwise winding (consistent for all rectangles).
                pen.moveTo((x0, y_bot))
                pen.lineTo((x0, y_top))
                pen.lineTo((x1, y_top))
                pen.lineTo((x1, y_bot))
                pen.closePath()
                any_pixel = True
            else:
                col += 1
    if not any_pixel:
        return None
    return pen.glyph()


def captured_table(font, stem, tag):
    """Decompile a captured FontForge table into the font."""
    raw = base64.b64decode("".join(CAPTURED[stem][tag]))
    table = newTable(tag)
    table.decompile(raw, font)
    return table


def scale_all(font, scale):
    """Scale glyf coordinates and all metric tables by `scale`."""

    def s(v):
        return round(v * scale)

    glyf = font["glyf"]
    for name in glyf.keys():
        g = glyf[name]
        if getattr(g, "numberOfContours", 0) > 0 and hasattr(g, "coordinates"):
            g.coordinates.scale((scale, scale))

    head = font["head"]
    head.unitsPerEm = TARGET_UPEM
    for attr in ("xMin", "yMin", "xMax", "yMax"):
        setattr(head, attr, s(getattr(head, attr)))

    hhea = font["hhea"]
    for attr in ("ascent", "descent", "lineGap", "advanceWidthMax",
                 "minLeftSideBearing", "minRightSideBearing", "xMaxExtent"):
        setattr(hhea, attr, s(getattr(hhea, attr)))

    os2 = font["OS/2"]
    for attr in ("sTypoAscender", "sTypoDescender", "sTypoLineGap",
                 "usWinAscent", "usWinDescent", "sxHeight", "sCapHeight",
                 "ySubscriptXSize", "ySubscriptYSize", "ySubscriptXOffset",
                 "ySubscriptYOffset", "ySuperscriptXSize",
                 "ySuperscriptYSize", "ySuperscriptXOffset",
                 "ySuperscriptYOffset", "yStrikeoutSize",
                 "yStrikeoutPosition", "xAvgCharWidth"):
        if hasattr(os2, attr):
            setattr(os2, attr, s(getattr(os2, attr)))

    post = font["post"]
    post.underlinePosition = s(post.underlinePosition)
    post.underlineThickness = s(post.underlineThickness)

    hmtx = font["hmtx"]
    for gname, (aw, lsb) in list(hmtx.metrics.items()):
        hmtx.metrics[gname] = (s(aw), s(lsb))


FAMILY_BASE = "Adobe Courier (TTF)"

# Fixed name-table strings, identical for every generated font.
COPYRIGHT = ("Copyright 1984-1989, 1994 Adobe Systems Incorporated. "
             "Copyright 1988, 1994 Digital Equipment Corporation.")
VERSION_STRING = "Version 1.000"
MANUFACTURER = "Adobe"
DESCRIPTION = "X.Org converted bitmap font"
LICENSE_DESCRIPTION = (
    "Copyright 1984-1989, 1994 Adobe Systems Incorporated. "
    "Copyright 1988, 1994 Digital Equipment Corporation. "
    "Adobe is a trademark of Adobe Systems Incorporated which may be "
    "registered in certain jurisdictions. Permission to use these trademarks "
    "is hereby granted only in association with the images described in this "
    "file. Permission to use, copy, modify, distribute and sell this software "
    "and its documentation for any purpose and without fee is hereby granted, "
    "provided that the above copyright notices appear in all copies and that "
    "both those copyright notices and this permission notice appear in "
    "supporting documentation, and that the names of Adobe Systems and "
    "Digital Equipment Corporation not be used in advertising or publicity "
    "pertaining to distribution of the software without specific, written "
    "prior permission. Adobe Systems and Digital Equipment Corporation make "
    "no representations about the suitability of this software for any "
    'purpose. It is provided "as is" without express or implied warranty.')
LICENSE_URL = "https://gitlab.freedesktop.org/xorg/font/adobe-100dpi"


def build_name_table(font, ppem, style):
    """Build the name table from scratch (Windows platform, English)."""
    subfamily = {
        "Regular": "Regular",
        "Bold": "Bold",
        "Oblique": "Oblique",
        "BoldOblique": "Bold Oblique",
    }[style]
    family = f"{FAMILY_BASE} {ppem}px"
    if subfamily == "Regular":
        full_name = family
    else:
        full_name = f"{family} {subfamily}"
    # PostScript name: unique per file (macOS identifies fonts by it),
    # restricted to printable ASCII without spaces and ()[]{}<>/%.
    ps_family = "".join(c for c in family if c.isalnum())
    ps_name = f"{ps_family}-{style}"

    records = {
        0: COPYRIGHT,
        1: family,
        2: subfamily,
        3: ps_name,
        4: full_name,
        5: VERSION_STRING,
        6: ps_name,
        8: MANUFACTURER,
        10: DESCRIPTION,
        13: LICENSE_DESCRIPTION,
        14: LICENSE_URL,
    }

    name_table = newTable("name")
    name_table.names = []
    for name_id, value in records.items():
        name_table.setName(value, name_id, 3, 1, 0x409)
    font["name"] = name_table


def mark_monospace(font):
    font["post"].isFixedPitch = 1
    panose = font["OS/2"].panose
    if panose.bFamilyType == 0:
        panose.bFamilyType = 2  # Latin Text
    panose.bProportion = 9      # Monospaced


def fix_style_bits(font, is_bold, is_italic):
    head = font["head"]
    mac = head.macStyle & ~0b11
    if is_bold:
        mac |= 0x1
    if is_italic:
        mac |= 0x2
    head.macStyle = mac

    os2 = font["OS/2"]
    fs = os2.fsSelection
    fs &= ~(0x01 | 0x20 | 0x40)
    if is_bold:
        fs |= 0x20
    if is_italic:
        fs |= 0x01
    if not is_bold and not is_italic:
        fs |= 0x40  # REGULAR
    os2.fsSelection = fs


def add_gasp(font):
    gasp = newTable("gasp")
    gasp.version = 1
    gasp.gaspRange = {0xFFFF: 0x01}  # GASP_GRIDFIT for all sizes, no GASP_DOGRAY
    font["gasp"] = gasp


def build_font(sources: Path, px: int, style: str,
               timestamp: int = DEFAULT_TIMESTAMP) -> TTFont:
    stem = f"AdobeCourier-{style}-{px}px"
    is_bold = "Bold" in style
    is_italic = "Oblique" in style

    bdf_font, glyphs, notdef_glyph = read_bdf_glyphs(bdf_path(sources, px, style))

    upem = px * UNITS_PER_PIXEL
    px_unit = UNITS_PER_PIXEL

    # Metrics from BDF (FontForge used FONT_ASCENT + 1 and -FONT_DESCENT).
    props = {k.decode("ascii") if isinstance(k, bytes) else k: v
             for k, v in bdf_font.properties.items()}
    font_ascent = int(props["FONT_ASCENT"])
    font_descent = int(props["FONT_DESCENT"])
    ascent = (font_ascent + 1) * px_unit
    descent = -font_descent * px_unit

    # Advance width: BDF DWIDTH is constant (monospace) -> use any glyph.
    sample = next(iter(glyphs.values()))
    advance = sample.advance * px_unit

    # Glyph order: .notdef + all codepoints sorted ascending.
    codepoints = sorted(glyphs.keys())
    glyph_names = [".notdef"]
    cp_to_name = {}
    for cp in codepoints:
        name = glyph_name_for(cp)
        cp_to_name[cp] = name
        glyph_names.append(name)

    font = TTFont(recalcBBoxes=False, recalcTimestamp=False)
    font.setGlyphOrder(glyph_names)

    # --- glyf / loca ---
    from fontTools.ttLib.tables._g_l_y_f import table__g_l_y_f, Glyph
    glyf = table__g_l_y_f()
    glyf.glyphs = {}
    glyf.glyphOrder = glyph_names
    notdef_outline = (build_pixel_outline(notdef_glyph, px_unit)
                      if notdef_glyph is not None else None)
    glyf[".notdef"] = notdef_outline if notdef_outline is not None else Glyph()
    for cp in codepoints:
        g = build_pixel_outline(glyphs[cp], px_unit)
        glyf[cp_to_name[cp]] = g if g is not None else Glyph()
    font["glyf"] = glyf
    font["loca"] = newTable("loca")

    # --- head ---
    head = newTable("head")
    head.tableVersion = 1.0
    head.fontRevision = 1.0
    head.checkSumAdjustment = 0
    head.magicNumber = 0x5F0F3CF5
    head.flags = 0x0001
    head.unitsPerEm = upem
    # fontTools stores head timestamps in the OpenType epoch (1904-01-01);
    # `timestamp` is given in the Unix epoch (1970-01-01).
    mac_timestamp = timestamp + MAC_EPOCH_OFFSET
    head.created = mac_timestamp
    head.modified = mac_timestamp
    head.xMin = head.yMin = head.xMax = head.yMax = 0
    head.macStyle = 0
    head.lowestRecPPEM = 1
    head.fontDirectionHint = 0
    head.indexToLocFormat = 0
    head.glyphDataFormat = 0
    font["head"] = head

    # --- hhea ---
    hhea = newTable("hhea")
    hhea.tableVersion = 0x00010000
    hhea.ascent = ascent
    hhea.descent = descent
    hhea.lineGap = 0
    hhea.advanceWidthMax = advance
    hhea.minLeftSideBearing = 0
    hhea.minRightSideBearing = 0
    hhea.xMaxExtent = 0
    hhea.caretSlopeRise = 1
    hhea.caretSlopeRun = 0
    hhea.caretOffset = 0
    hhea.reserved0 = hhea.reserved1 = hhea.reserved2 = hhea.reserved3 = 0
    hhea.metricDataFormat = 0
    hhea.numberOfHMetrics = 1
    font["hhea"] = hhea

    # --- hmtx ---
    # The left side bearing equals the x position of the left-most black pixel,
    # except for a few glyphs captured in LSB_EXCEPTIONS (see that module).
    exceptions = LSB_EXCEPTIONS.get(stem, {})
    hmtx = newTable("hmtx")
    notdef = glyf[".notdef"]
    if getattr(notdef, "numberOfContours", 0) > 0:
        notdef.recalcBounds(glyf)
        notdef_lsb = notdef.xMin
    else:
        notdef_lsb = 0
    hmtx.metrics = {".notdef": (advance, notdef_lsb)}
    for cp in codepoints:
        name = cp_to_name[cp]
        if name in exceptions:
            lsb = exceptions[name]
        else:
            fb = first_black_column(glyphs[cp])
            lsb = 0 if fb is None else (glyphs[cp].bbX + fb) * px_unit
        hmtx.metrics[name] = (advance, lsb)
    font["hmtx"] = hmtx

    # --- maxp ---
    maxp = newTable("maxp")
    maxp.tableVersion = 0x00010000
    maxp.numGlyphs = len(glyph_names)
    maxp.maxPoints = 0
    maxp.maxContours = 0
    maxp.maxCompositePoints = 0
    maxp.maxCompositeContours = 0
    maxp.maxZones = 1
    maxp.maxTwilightPoints = 0
    maxp.maxStorage = 0
    maxp.maxFunctionDefs = 0
    maxp.maxInstructionDefs = 0
    maxp.maxStackElements = 0
    maxp.maxSizeOfInstructions = 0
    maxp.maxComponentElements = 0
    maxp.maxComponentDepth = 0
    font["maxp"] = maxp

    # --- cmap ---
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    cmap = newTable("cmap")
    cmap.tableVersion = 0
    sub = CmapSubtable.getSubtableClass(4)(4)
    sub.platformID = 3
    sub.platEncID = 1
    sub.format = 4
    sub.language = 0
    sub.cmap = {cp: cp_to_name[cp] for cp in codepoints}
    cmap.tables = [sub]
    font["cmap"] = cmap

    # --- name table ---
    build_name_table(font, px, style)

    # --- captured tables (pre-scale) ---
    for tag in ("OS/2", "post", "PCLT"):
        font[tag] = captured_table(font, stem, tag)

    # Recalculate glyf bounds and switch to long loca like make-windows-outline.
    font.recalcBBoxes = True
    font["head"].indexToLocFormat = 0

    scale_all(font, TARGET_UPEM / upem)
    mark_monospace(font)
    fix_style_bits(font, is_bold, is_italic)
    add_gasp(font)

    return font


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sources", default=str(SCRIPT_DIR.parent / "sources"),
                    help="BDF source root (default: ../sources)")
    ap.add_argument("--out", default=str(SCRIPT_DIR.parent / "fonts"),
                    help="output directory for .ttf files (default: ../fonts)")
    ap.add_argument("--timestamp", type=int, default=None,
                    help="font timestamp in seconds since the Unix epoch "
                         "(default: SOURCE_DATE_EPOCH, else %s UTC)"
                         % DEFAULT_TIMESTAMP_UTC)
    args = ap.parse_args(argv[1:])

    if args.timestamp is not None:
        timestamp = args.timestamp
    elif os.environ.get("SOURCE_DATE_EPOCH"):
        timestamp = int(os.environ["SOURCE_DATE_EPOCH"])
    else:
        timestamp = DEFAULT_TIMESTAMP

    sources = Path(args.sources)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    count = 0
    for px in sorted(PIXEL_SOURCE):
        for style in STYLES:
            font = build_font(sources, px, style, timestamp)
            dst = out / f"AdobeCourier-{style}-{px}px.ttf"
            font.save(str(dst))
            font.close()
            count += 1
            print(f"  {dst.name}")
    print(f"Done. {count} .ttf files written to {out}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
