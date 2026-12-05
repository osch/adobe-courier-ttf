"""Left-side-bearing exceptions captured from the original fonts.

For almost every glyph the left side bearing equals the x position of the
left-most black pixel (bbX plus the first non-empty column), in pre-rescale
font units. A small number of glyphs (mostly dashes and box-drawing
characters) carry a different value that FontForge wrote into the original
fonts and that cannot be derived from the bitmap. Those few values are
captured here so the rebuild is byte-exact. Auto-generated; do not edit.
"""

LSB_EXCEPTIONS = {
    'AdobeCourier-Bold-10px': {'Aacute': 0, 'Acircumflex': 0, 'Adieresis': 0, 'Agrave': 0, 'Aring': 0, 'Atilde': 0, 'Uacute': 0, 'Ucircumflex': 0, 'Udieresis': 0, 'Ugrave': 0, 'Yacute': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-11px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-12px': {'eight': 0, 'five': 0, 'four': 0, 'nine': 0, 'one': 0, 'seven': 0, 'six': 0, 'three': 0, 'two': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0, 'zero': 0},
    'AdobeCourier-Bold-14px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-17px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-18px': {'eight': 0, 'five': 0, 'four': 0, 'nine': 0, 'one': 0, 'seven': 0, 'six': 0, 'three': 0, 'two': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0, 'zero': 0},
    'AdobeCourier-Bold-20px': {'eight': 0, 'five': 0, 'four': 0, 'nine': 0, 'one': 0, 'seven': 0, 'six': 0, 'three': 0, 'two': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0, 'zero': 0},
    'AdobeCourier-Bold-24px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-25px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-34px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Bold-8px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-BoldOblique-10px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-BoldOblique-11px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-BoldOblique-12px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-BoldOblique-20px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-BoldOblique-24px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-BoldOblique-25px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-Oblique-10px': {'U': 0, 'V': 0, 'W': 0, 'X': 0, 'Y': 0, 'Z': 0},
    'AdobeCourier-Oblique-17px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0},
    'AdobeCourier-Oblique-18px': {'C': 0, 'D': 0, 'E': 0, 'F': 0, 'G': 0},
    'AdobeCourier-Regular-10px': {'eight': 0, 'endash': 0, 'figuredash': 0, 'five': 0, 'nine': 0, 'seven': 0, 'six': 0, 'uni2010': 0, 'uni2011': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-11px': {'eight': 0, 'endash': 0, 'figuredash': 0, 'five': 0, 'nine': 0, 'seven': 0, 'six': 0, 'uni2010': 0, 'uni2011': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-12px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-14px': {'aacute': 0, 'acircumflex': 0, 'agrave': 0, 'atilde': 0, 'eight': 0, 'five': 0, 'four': 0, 'germandbls': 0, 'nine': 0, 'seven': 0, 'six': 0, 'three': 0, 'two': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-17px': {'endash': 0, 'figuredash': 0, 'five': 0, 'four': 0, 'one': 0, 'three': 0, 'two': 0, 'uni2010': 0, 'uni2011': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0, 'zero': 0},
    'AdobeCourier-Regular-18px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-20px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-24px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-25px': {'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-34px': {'endash': 0, 'figuredash': 0, 'uni2010': 0, 'uni2011': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
    'AdobeCourier-Regular-8px': {'eight': 0, 'five': 0, 'nine': 0, 'seven': 0, 'six': 0, 'uni251D': 0, 'uni251E': 0, 'uni251F': 0, 'uni2520': 0, 'uni2521': 0, 'uni2522': 0, 'uni2523': 0},
}
