"""Captured table bytes per font file.

These OpenType tables (OS/2, post and PCLT) contain values that cannot be
derived from the BDF data alone. They are captured here verbatim so the
fonts can be rebuilt reproducibly without FontForge. All other tables
(glyf, cmap, hmtx, loca, maxp, hhea, head, name) are reconstructed by
bdf2ttf.py.

Each entry stores base64-encoded raw table data (before upem rescaling).
Auto-generated; do not edit by hand.
"""

CAPTURED = {
    'AdobeCourier-Bold-10px': {
        'OS/2': (
            "AAUEzQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUHCP5wAAAHCAGQAAAAAwAAAAAEAATNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-11px': {
        'OS/2': (
            "AAUEXQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUHCP5wAAAHCAGQAAAAAwAAAAADowReAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEXQOjAABgAAOjAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-12px': {
        'OS/2': (
            "AAUEqwK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUImP2oAAAImAJYAAAAAwAAAAAEAAVWAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEqwQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-14px': {
        'OS/2': (
            "AAUFJQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUKKP2oAAAKKAJYAAAAAwAAAAAEAAUlAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFJQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-17px': {
        'OS/2': (
            "AAUEtQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUKKP2oAAAKKAJYAAAAAwAAAAADTAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-18px': {
        'OS/2': (
            "AAUE5AK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZULuPzgAAALuAMgAAAAAwAAAAAEAATkAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAE5AQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-20px': {
        'OS/2': (
            "AAUEZgK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUK8PwYAAAK8APoAAAAAwAAAAADmgRnAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEZgOaAABgAAOaAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-24px': {
        'OS/2': (
            "AAUFAAK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUPoPwYAAAPoAPoAAAAAwAAAAADqwUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFAAOrAABgAAOrAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-25px': {
        'OS/2': (
            "AAUEzQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUO2PwYAAAO2APoAAAAAwAAAAADhgTNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQOFAABgAAOFAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-34px': {
        'OS/2': (
            "AAUEtQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUSwPqIAAASwAV4AAAAAwAAAAADiAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQOIAABgAAOIAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Bold-8px': {
        'OS/2': (
            "AAUD6AK8AAUAAAGZAZkAAAGZAZkBmQAAAZkBAAIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgJZUGQP5wAAAGQAGQAAAAAwAAAAAEAAUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAGAAQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-10px': {
        'OS/2': (
            "AAUEzQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEHCP5wAAAHCAGQAAAAAwAAAAAEAATNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-11px': {
        'OS/2': (
            "AAUEXQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEHCP5wAAAHCAGQAAAAAwAAAAADowReAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEXQOjAABgAAOjAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-12px': {
        'OS/2': (
            "AAUEqwK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEImP2oAAAImAJYAAAAAwAAAAAEAAVWAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEqwQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-14px': {
        'OS/2': (
            "AAUFJQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEKKP2oAAAKKAJYAAAAAwAAAAAEAAUlAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFJQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-17px': {
        'OS/2': (
            "AAUEtQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEKKP2oAAAKKAJYAAAAAwAAAAADTAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-18px': {
        'OS/2': (
            "AAUE5AK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInELuPzgAAALuAMgAAAAAwAAAAAEAATkAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAE5AQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-20px': {
        'OS/2': (
            "AAUEZgK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEK8PwYAAAK8APoAAAAAwAAAAADmgRnAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEZgOaAABgAAOaAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-24px': {
        'OS/2': (
            "AAUFAAK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEPoPwYAAAPoAPoAAAAAwAAAAADqwUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFAAOrAABgAAOrAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-25px': {
        'OS/2': (
            "AAUEzQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEO2PwYAAAO2APoAAAAAwAAAAADhgTNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQOFAABgAAOFAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-34px': {
        'OS/2': (
            "AAUEtQK8AAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInESwPqIAAASwAV4AAAAAwAAAAADiAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQOIAABgAAOIAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-BoldOblique-8px': {
        'OS/2': (
            "AAUD6AK8AAUAAAGZAZkAAAGZAZkBmQAAAZkBAAIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAoAAgInEGQP5wAAAGQAGQAAAAAwAAAAAEAAUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAGAAQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDADAEAA"
        ),
    },
    'AdobeCourier-Oblique-10px': {
        'OS/2': (
            "AAUEzQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEHCP5wAAAHCAGQAAAAAwAAAAAEAATNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-11px': {
        'OS/2': (
            "AAUEXQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEHCP5wAAAHCAGQAAAAAwAAAAADowReAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEXQOjAABgAAOjAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-12px': {
        'OS/2': (
            "AAUEqwGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEImP2oAAAImAJYAAAAAwAAAAAEAAVWAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEqwQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-14px': {
        'OS/2': (
            "AAUFJQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEKKP2oAAAKKAJYAAAAAwAAAAAEAAUlAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFJQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-17px': {
        'OS/2': (
            "AAUH0AGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEKKP2oAAAKKAJYAAAAAwAAAAADTAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-18px': {
        'OS/2': (
            "AAUE5AGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInELuPzgAAALuAMgAAAAAwAAAAADjwTkAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAE5AOOAABgAAOOAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-20px': {
        'OS/2': (
            "AAUEZgGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEK8PzgAAAK8AMgAAAAAwAAAAADNARnAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEZgMzAABgAAMzAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-24px': {
        'OS/2': (
            "AAUFAAGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEPoPwYAAAPoAPoAAAAAwAAAAADqwSrAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFAAOrAABgAAOrAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-25px': {
        'OS/2': (
            "AAUEzQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEOEPwYAAAOEAPoAAAAAwAAAAADhgR7AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQOFAABgAAOFAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-34px': {
        'OS/2': (
            "AAUEtQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInESwPtQAAASwASwAAAAAwAAAAADTAR5AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Oblique-8px': {
        'OS/2': (
            "AAUD6AGQAAUAAAGZAZkAAAGZAZkBmQAAAZkBAAIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgInEGQP5wAAAGQAGQAAAAAwAAAAAEAAUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAGAAQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-10px': {
        'OS/2': (
            "AAUEzQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUHCP5wAAAHCAGQAAAAAwAAAAAEAATNAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-11px': {
        'OS/2': (
            "AAUEXQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUHCP5wAAAHCAGQAAAAAwAAAAADowReAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEXQOjAABgAAOjAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-12px': {
        'OS/2': (
            "AAUEqwGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUImP2oAAAImAJYAAAAAwAAAAAEAAVWAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEqwQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-14px': {
        'OS/2': (
            "AAUFJQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUKKP2oAAAKKAJYAAAAAwAAAAAEAAUlAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFJQQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-17px': {
        'OS/2': (
            "AAUEtQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUKKP2oAAAKKAJYAAAAAwAAAAADTAS1AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-18px': {
        'OS/2': (
            "AAUE5AGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZULuPzgAAALuAMgAAAAAwAAAAADjwTkAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAE5AOOAABgAAOOAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-20px': {
        'OS/2': (
            "AAUEZgGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUK8PzgAAAK8AMgAAAAAwAAAAADNARnAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEZgMzAABgAAMzAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-24px': {
        'OS/2': (
            "AAUFAAGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUPoPwYAAAPoAPoAAAAAwAAAAADqwSrAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAFAAOrAABgAAOrAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-25px': {
        'OS/2': (
            "AAUEzQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUOEPwYAAAOEAPoAAAAAwAAAAADhgR7AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEzQOFAABgAAOFAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-34px': {
        'OS/2': (
            "AAUEtQGQAAUAAAGZAZkAAAGZAZkBmQAAAZkA5AIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUSwPtQAAASwASwAAAAAwAAAAADTAR5AAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAEtQNLAABgAANLAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
    'AdobeCourier-Regular-8px': {
        'OS/2': (
            "AAUD6AGQAAUAAAGZAZkAAAGZAZkBmQAAAZkBAAIAAAAAAAAAAAAAAAAAAAD//wAA//8AAAP/AAAA"
            "AEFEQkUAwAAgJZUGQP5wAAAGQAGQAAAAAwAAAAAEAAUAAAAAFAAAAAD//w=="
        ),
        'post': (
            "AAMAAAAAAAD/OABkAAAAAQAAAAAAAAAAAAAAAAAAAAA="
        ),
        'PCLT': (
            "AAEAAAAAAAAGAAQAAABgAAQAAABYMTEgZm9udCAgICAgICAg/////wv///5YMTFSMDD+AEAA"
        ),
    },
}
