# Adobe Courier (TTF)

Outline TrueType (`.ttf`) version of the classic **Adobe Courier** X11 bitmap font, reproducibly built from the original X.Org
BDF sources. Every pixel of the original bitmaps becomes a small outline square, so at the matching size the fonts look
pixel-identical to the X11 originals.

These fonts are made **primarily for Windows**, where bitmap fonts are no longer usable in modern applications. They are ordinary
TrueType fonts and also work on Linux and macOS. On Linux, however, the sister project
[adobe-courier-otb](https://github.com/osch/adobe-courier-otb) is usually the better choice (see [TTF or OTB?](#ttf-or-otb)).

`Adobe Courier (TTF) 12px` at 9 pt in Windows Terminal (100 % scaling), showing the output of `demo/font-demo.ps1`:

<img src="screenshot.png" alt="Adobe Courier (TTF) 12px in Windows Terminal, showing the Regular, Bold, Italic and Bold Italic
styles along with digits, punctuation, symbols, accented letters and box-drawing characters">

## Background

The **Adobe Courier** bitmap font family carries copyright notices by Adobe Systems Incorporated (1984-1989, 1994) and Digital
Equipment Corporation (1988, 1994). It has shipped with the X Window System for a very long time as part of the
`xorg-fonts-100dpi` and `xorg-fonts-75dpi` packages. The fonts were originally distributed in BDF / PCF form, accompanied by a
permissive (MIT/X11-style) license notice that allows redistribution and modification (see `LICENSE`).

Windows does not usefully render bitmap fonts in modern editors and terminals: a `.ttf` that merely *embeds* the bitmap strikes is
ignored by GDI (Notepad++) and DirectWrite (Windows Terminal, VS Code) - they draw nothing. The approach that actually works is to
convert every black pixel of the bitmap into a real outline rectangle. The result is an ordinary outline `.ttf` that every
application renders, and at the right size it looks exactly like the original bitmap.

### Original sources

- X.Org master repository (BDF originals): https://gitlab.freedesktop.org/xorg/font/adobe-100dpi
  and https://gitlab.freedesktop.org/xorg/font/adobe-75dpi
- Debian / Ubuntu packages: `xfonts-100dpi`, `xfonts-75dpi`
- Arch Linux package: `xorg-fonts-100dpi`, `xorg-fonts-75dpi`
- Fedora / RHEL: `xorg-x11-fonts-100dpi`, `xorg-x11-fonts-75dpi`

See `SOURCES.md` for the exact files, checksums and the pixel-size-to-BDF mapping.

## TTF or OTB?

|                                   | `Adobe Courier (TTF)` (this project)                    | [`Adobe Courier (OTB)`](https://github.com/osch/adobe-courier-otb) |
| --------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------ |
| Format                            | outline TrueType (pixels as squares)                    | OpenType Bitmap (real bitmap strikes)                              |
| Windows                           | **yes** - the main purpose of this project              | no                                                                 |
| Linux (GTK / Pango, Qt)           | yes                                                     | **yes - recommended**                                              |
| macOS                             | yes                                                     | no                                                                 |
| Crisp rendering                   | only at matching sizes; subject to anti-aliasing        | always (native bitmaps)                                            |
| Font family                       | one family per pixel size (`Adobe Courier (TTF) 12px`)  | one family with all sizes (`Adobe Courier (OTB)`)                  |
| Line spacing variants             | no                                                      | yes (OTB1, OTB2)                                                   |
| Applications without bitmap fonts | yes                                                     | no                                                                 |
| Printing / PDF export             | yes, scales cleanly                                     | limited                                                            |

On Linux the TTF version can still be useful for applications that only accept scalable outline fonts (e.g. Java applications
such as the JetBrains IDEs, or font pickers that hide bitmap fonts), and for printing or PDF export.

Both projects use distinct family names, so they can be installed side by side.

## Fonts

`fonts/` contains 44 ready-to-install `.ttf` files: 11 pixel sizes, each in Regular, Bold, Oblique (italic) and Bold Oblique.

Available pixel sizes: 8, 10, 11, 12, 14, 17, 18, 20, 24, 25, 34.

Because Windows keeps only one file per (family, style) pair, the pixel size is part of the family name. Each pixel size is its
own family with the usual Regular / Bold / Italic / Bold Italic members:

- `Adobe Courier (TTF) 8px`
- `Adobe Courier (TTF) 12px`
- ...
- `Adobe Courier (TTF) 34px`

## Installation

Install only the pixel sizes you need, or all of them.

### Windows

Select the desired `.ttf` files from `fonts/` and either:

- right-click and choose **Install** (current user), or
- right-click and choose **Install for all users** (needs admin), or
- copy them to `%LOCALAPPDATA%\Microsoft\Windows\Fonts` (current user) or `C:\Windows\Fonts` (all users).

### Linux

> **Note:** On Linux the bitmap version [adobe-courier-otb](https://github.com/osch/adobe-courier-otb) is normally the better
> choice: it is always crisp regardless of anti-aliasing settings, has all pixel sizes in one family and offers variants with
> extra line spacing. Use the TTF version only for applications that cannot use bitmap fonts, or for printing / PDF export.

For the current user:

```sh
mkdir -p ~/.local/share/fonts/adobe-courier-ttf
cp fonts/*.ttf ~/.local/share/fonts/adobe-courier-ttf/
fc-cache -f
```

System-wide: use `/usr/local/share/fonts/adobe-courier-ttf/` instead (with `sudo`).

Uninstall:

```sh
rm -rf ~/.local/share/fonts/adobe-courier-ttf && fc-cache -f
```

### macOS

Double-click the `.ttf` files and choose **Install** in Font Book, or copy them to `~/Library/Fonts` (current user) or
`/Library/Fonts` (all users).

## Selecting the font and a crisp size

Pick the family name that matches the pixel size you installed, e.g. `Adobe Courier (TTF) 12px`, then choose Regular / Bold /
Italic as usual.

These are pixel outlines, so they only look crisp when one bitmap pixel maps onto a whole number of screen pixels. At
**100 % display scaling (96 DPI)** the crisp point sizes are:

| Pixel size | Crisp point sizes (100 % DPI)   |
| ---------- | ------------------------------- |
| 8px        | 6, 12, 18                       |
| 10px       | 7.5, 15, 22.5 (fractional)      |
| 11px       | 8.25, 16.5, 24.75 (fractional)  |
| 12px       | 9, 18, 27                       |
| 14px       | 10.5, 21, 31.5 (fractional)     |
| 17px       | 12.75, 25.5, 38.25 (fractional) |
| 18px       | 13.5, 27, 40.5 (fractional)     |
| 20px       | 15, 30, 45                      |
| 24px       | 18, 36, 54                      |
| 25px       | 18.75, 37.5, 56.25 (fractional) |
| 34px       | 25.5, 51, 76.5 (fractional)     |

`12px` at `9pt` is a good, sharp default for a terminal or editor. Applications that only accept whole point sizes (e.g.
Notepad++) should use a pixel size whose crisp sizes are integers (8, 12, 20 or 24px). Applications that take the size in pixels
(e.g. VS Code `editor.fontSize`) simply use the pixel size itself or a multiple of it.

At other display-scaling levels the crisp point sizes are `pixel_size x 0.75 / scaling x k`; the general rule is that
`point_size x (96 x scaling) / 72` must be a whole multiple of the pixel size.

macOS always uses 72 points per inch for font sizes, so there the crisp sizes are simply the pixel size and its multiples
(e.g. 12 pt for `12px`; on Retina displays every size that is a multiple of half the pixel size).

### Anti-aliasing

The rendered pixels are still anti-aliased by the OS (a `gasp` table asks for grid-fitting without gray, but most renderers
ignore it).

- **Windows:** Windows Terminal uses grayscale anti-aliasing (no colour fringes). Notepad++ shows colour fringes when it renders
  with **DirectWrite/Direct2D**; switch its rendering to **GDI** (Settings -> Preferences -> MISC) to remove them.
- **Linux:** anti-aliasing can be switched off for these fonts only with a fontconfig rule, e.g.
  `~/.config/fontconfig/conf.d/50-adobe-courier-ttf.conf`, followed by `fc-cache -f`:

  ```xml
  <?xml version="1.0"?>
  <!DOCTYPE fontconfig SYSTEM "fonts.dtd">
  <fontconfig>
    <match target="font">
      <test name="family" compare="contains"><string>Adobe Courier (TTF)</string></test>
      <edit name="antialias" mode="assign"><bool>false</bool></edit>
      <edit name="hinting" mode="assign"><bool>false</bool></edit>
    </match>
  </fontconfig>
  ```

## Building from source

The `.ttf` files are reproducibly generated from the X.Org BDF sources in `sources/` by a single pure-Python script (no FontForge
required):

```sh
make            # create a venv, install pinned deps, build into fonts/
make verify     # rebuild into a temp dir and confirm byte-identical output
```

Or manually:

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/bdf2ttf.py            # writes fonts/*.ttf
```

Requires Python 3 with `fontTools` and `bdflib` (pinned in `requirements.txt`). The build is deterministic; see `SOURCES.md` for
the source origin, the pixel-size-to-BDF mapping, and the reproducibility details.

## License and redistribution

The Adobe Courier bitmap font data is covered by a permissive (MIT/X11-style, HPND) license; the copyright and permission notice
are embedded in every `.ttf` (name table IDs 0 and 13). See `LICENSE` for the full text.

The build scripts and documentation are released into the public domain (0BSD); see `LICENSE`.

Adobe is a trademark of Adobe Inc. This project is not affiliated with or endorsed by Adobe; it only repackages the freely
licensed X11 bitmap font of that name.
