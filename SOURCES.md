# Sources and reproducibility

This document records exactly where the font data comes from and how the
`.ttf` files are reproduced from it.

## Origin of the bitmap data

The glyph bitmaps are the classic **Adobe Courier** X11 bitmap fonts,
distributed as BDF source files by the X.Org project:

- https://gitlab.freedesktop.org/xorg/font/adobe-100dpi
- https://gitlab.freedesktop.org/xorg/font/adobe-75dpi

The same data ships in every major distribution, e.g. `xorg-fonts-100dpi`
/ `xorg-fonts-75dpi` (Arch/Manjaro), `xfonts-100dpi` / `xfonts-75dpi`
(Debian/Ubuntu), `xorg-x11-fonts-100dpi` (Fedora/RHEL).

The upstream BDF files are checked into this repository under
`sources/adobe-100dpi/` and `sources/adobe-75dpi/`, together with the
upstream `COPYING` files. Only the Courier faces (`courR`, `courB`,
`courO`, `courBO`) are used by the build; the other families in those
directories are kept for completeness and are ignored.

## Build chain

The build is a single step in pure Python (no FontForge required):

```
sources/adobe-{100,75}dpi/cour*.bdf
        |  scripts/bdf2ttf.py  (fontTools + bdflib)
        v
fonts/AdobeCourier-<Style>-<px>px.ttf
```

For each glyph, every black pixel of the bitmap is turned into a filled
outline rectangle. The result is an ordinary outline `.ttf` that every
application renders and that, at the matching size, looks
pixel-identical to the original bitmap. See the header of
`scripts/bdf2ttf.py` for details.

## Pixel size to BDF mapping

The 11 pixel sizes come from both DPI sets. The pixel size is taken from
the BDF `PIXEL_SIZE` field, not from the file name (the file name encodes
the point size at a given DPI).

| px | DPI set       | BDF files (R / B / O / BO)            |
| -- | ------------- | ------------------------------------- |
| 8  | adobe-75dpi   | courR08 courB08 courO08 courBO08      |
| 10 | adobe-75dpi   | courR10 courB10 courO10 courBO10      |
| 11 | adobe-100dpi  | courR08 courB08 courO08 courBO08      |
| 12 | adobe-75dpi   | courR12 courB12 courO12 courBO12      |
| 14 | adobe-75dpi   | courR14 courB14 courO14 courBO14      |
| 17 | adobe-100dpi  | courR12 courB12 courO12 courBO12      |
| 18 | adobe-75dpi   | courR18 courB18 courO18 courBO18      |
| 20 | adobe-100dpi  | courR14 courB14 courO14 courBO14      |
| 24 | adobe-75dpi   | courR24 courB24 courO24 courBO24      |
| 25 | adobe-100dpi  | courR18 courB18 courO18 courBO18      |
| 34 | adobe-100dpi  | courR24 courB24 courO24 courBO24      |

## Derived metrics

All metrics are derived deterministically from the BDF data:

- `unitsPerEm` intermediate value: `pixel_size * 200`, rescaled to 2048.
- `ascender = FONT_ASCENT + 1` (pixels), `descender = -FONT_DESCENT`.
- advance width: the BDF `DWIDTH` (constant, the fonts are monospaced).
- left side bearing: x of the left-most black pixel, with a few captured
  exceptions (see below).

## Captured values

A few OpenType table values cannot be derived from the BDF data alone.
To keep the build reproducible these are captured verbatim as data:

- `scripts/fontforge_tables.py` - the `OS/2`, `post`, `PCLT` and `name`
  tables (base64), per font file.
- `scripts/glyph_names.py` - the codepoint-to-glyph-name map.
- `scripts/lsb_exceptions.py` - the few left-side-bearing values that
  differ from the left-most-black-pixel rule.

These capture tables are the only non-derivable inputs; everything else
(glyph outlines, cmap, hmtx, loca, maxp, head metrics, hhea) is rebuilt
from the BDF bitmaps. The font timestamps are set to a fixed value
(2000-01-01) so the build is deterministic.

## Verifying reproducibility

`make verify` rebuilds the fonts into a temporary directory and compares
them against the checked-in `fonts/`:

```sh
make verify
```

The build is deterministic: building twice produces byte-identical
output.

## SHA-256 of the Courier BDF sources

```
a2f03fd1098b59c5e6f5f8d7c09d534fd720320191342ef6981857af1c2f22d1  adobe-100dpi/courB08.bdf
ca6dd7c465a706ac81dbb3d1bca171ab54965a3f504105f7160cdecb8bd16763  adobe-100dpi/courB10.bdf
575099289c5053239e28e825efa2769659009d423bc92bf048bc97a2d7ee92af  adobe-100dpi/courB12.bdf
5c3600fa68f9a27583f2905e90cb0a77ab24d1ba411015e5793f3a52c9c45264  adobe-100dpi/courB14.bdf
b03791f50c47a90a1e9c8f9ac575f25f18964d5aa90b63d91a8c660667abefc2  adobe-100dpi/courB18.bdf
67ec2e814e387986f2510ee94444c05056d3edb53d31ece12ccdfc6967407749  adobe-100dpi/courB24.bdf
d03744280546947f7a6147340c0bbea361f56a3b1c4314fb20d5d069a6aaeaa1  adobe-100dpi/courBO08.bdf
d7b74f132be1d9a893f6202d378a8fdd5bbf6accc42c094a7f914806cd19446c  adobe-100dpi/courBO10.bdf
75798d6e49c211c950071a4866f4231b560d874d5e5e9ba09ba3c1ed2196d5f0  adobe-100dpi/courBO12.bdf
d90958a987320594871f1a0fa8954a597806d9c63ce16bf2d28e2b8edf9c4c3b  adobe-100dpi/courBO14.bdf
09c1920fe91f5ff77310a903ed724d1a55f4eddc71ddeb914e6759d12d6e2f29  adobe-100dpi/courBO18.bdf
c4d0b896b59ba270227f9b893c361a2c411f8b0363569ba829a6f1c63c502628  adobe-100dpi/courBO24.bdf
81ff6a103d7effd2fd3403ff60e2170866cdb96a86503a0fb6d9e0413a30ef58  adobe-100dpi/courO08.bdf
4548d36ad89dcaaf3b48a4445e1c5077aca6e6de69f3cd2feb909597c058885f  adobe-100dpi/courO10.bdf
7ca33e7465d5df42cda6020a0d23a709d26692d4d275a55dee82d4548a36e884  adobe-100dpi/courO12.bdf
7ff6861bdc440cebd87bc7021c8b4c2330069a6a87b6ce80f4ce2b44cd90c037  adobe-100dpi/courO14.bdf
2dad5cebceace47df066516d8d031dc8d93894a8f8989a140d1e236059bba9f7  adobe-100dpi/courO18.bdf
989f37a009252e4e27ed7a298279ce87e6b7710a074e11208b2e2cafd3bc18f2  adobe-100dpi/courO24.bdf
0e703eaddbec206f83614af904eeb0aa72b3366aa91cfc70f0dc29b3ca6c8632  adobe-100dpi/courR08.bdf
a4ea4a4800529368c0750f91fb1a4e0aa7da6dd11427fa53fafa0a9bb38e4cd5  adobe-100dpi/courR10.bdf
47f1d9882574e7362af1d79e0428442646bdb85ee02c84373bc98310c583d2eb  adobe-100dpi/courR12.bdf
6b66c2bfef8c5ef762af6841e3c97fe601f4f32fcc97807a7d0aa87c0ebcf06f  adobe-100dpi/courR14.bdf
7aa5ea013ccafb54c930641d2287c97513b9b57c3ec5f3a0d47c402c9c0bbb2a  adobe-100dpi/courR18.bdf
336ce852c46f0bab88cd90deb249a266e624f975f96454f8f5f9a59beddb7664  adobe-100dpi/courR24.bdf
a1a34528f15bdbdb458af90dd3ecc05b161a14674730bf1848a4871995548657  adobe-75dpi/courB08.bdf
d59e1d4689ba983097d7a7b75b056764f998c3bcfbe6a914ad9add6f6906d9d5  adobe-75dpi/courB10.bdf
a87eb68fa0e91aba96ee34132d5ba20df8a2341dcf589592ed1d1279f514f8c1  adobe-75dpi/courB12.bdf
5e3b61612da96bdabb417aee886b48154c61dcf86ddf179b446a2fc91940a8a6  adobe-75dpi/courB14.bdf
a8c044b0fb386810e382be8efa8a354281b763f02c06aadae527cee9635aed2a  adobe-75dpi/courB18.bdf
032dfb7c3b5567498c0a36c0b98b38525938129e30d19cfd1ebc6d31c6735ead  adobe-75dpi/courB24.bdf
e95a9db74cacb2068d933d1a75d58b58f7e3cd61a295dca026ffe77b20540e6f  adobe-75dpi/courBO08.bdf
9100988f066eb6df25b7a0a4cb404d0efb0cb50aa12767901ba20293147beb3c  adobe-75dpi/courBO10.bdf
f505a072bebe2c36a703a0a78a73d805b4db1cd19554b85c7bb20e8f484ec174  adobe-75dpi/courBO12.bdf
14b0188c261019e1ba7d2022d76aa1a77944283b0700e970079924b245d6c46c  adobe-75dpi/courBO14.bdf
a2eb68b0988f20fc1bcc82556754ae1598d812079cb92bacbd58b447d2779028  adobe-75dpi/courBO18.bdf
e23d4faee9b9bff1c91d81a42c50a1f0d284cce1975386799d784265c5af47fc  adobe-75dpi/courBO24.bdf
0e0fb9996f13bcde1434484430e25faf280daf9c4f4a10badb3b16201ca855a5  adobe-75dpi/courO08.bdf
3813daa799a95f7a6568cf93c9fc07a102acfbd3026d89bd1b5974d5c21f510f  adobe-75dpi/courO10.bdf
f32f9dbd1e87b7b938877d39b18d44e72a13d881659cb8485ccb4aed63f94c36  adobe-75dpi/courO12.bdf
2f21cefa9fe0d1fc27692eff8942aa156da9633b266b429f0d1cf54fc0da38d1  adobe-75dpi/courO14.bdf
cd88ca35720cc15f74f42f8a5fa83d4d426833994ce952e8e5fc5082bf6d395f  adobe-75dpi/courO18.bdf
bfd45dcc260d2ad500993e6443005f9cb4e58d3b6479861b5518d72863b98419  adobe-75dpi/courO24.bdf
e24b85bbd70d5e7ffa253f2cea87aa6298968f89780e6e244d9456132fdb51f5  adobe-75dpi/courR08.bdf
61db0ca62afba9c038fc05ca9d619b366267adbb191133b9ef3ae9d486df9ae2  adobe-75dpi/courR10.bdf
cf6c7c253b3ab2ca20cabf374c49e597028d7924af4badec2c923a3004a294e2  adobe-75dpi/courR12.bdf
aa52bbd8952818e40538297dfcbe8c0226a48c3f0cb9c03e3b4b2a59a4151159  adobe-75dpi/courR14.bdf
1d38a152e0724856428b80a2979aa65a8a658be127b598ec973c57301ef37525  adobe-75dpi/courR18.bdf
01cef9a0e179b7d23ade8cd111ea3e205ffda8ebf02d5d430652e59d94f85181  adobe-75dpi/courR24.bdf
```
