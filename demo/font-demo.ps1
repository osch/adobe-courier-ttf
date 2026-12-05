# Font demo for Adobe Courier (TTF) - a PowerShell script.
#
# Prints a sample that shows the character set and the Regular, Bold, Italic
# and Bold Italic styles. Bold and italic are requested via ANSI escape
# sequences, so the terminal picks the matching font member. Set your terminal
# or editor font to e.g. "Adobe Courier (TTF) 12px" before running.
#
# Run it with PowerShell 7 (pwsh), if installed:
#
#   pwsh -File demo\font-demo.ps1
#
# or with the Windows PowerShell 5.1 that ships with Windows. It blocks .ps1
# scripts by default (execution policy "Restricted"), hence the extra option:
#
#   powershell -ExecutionPolicy Bypass -File demo\font-demo.ps1
#
# The output contains nothing private. Non-ASCII glyphs (accents, symbols,
# box-drawing and block elements) are built from Unicode code points so this
# script file stays pure ASCII.

try {
    $OutputEncoding = [System.Text.Encoding]::UTF8
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8

    $e = [char]27
    $reset  = "$e[0m"
    $bold   = "$e[1m"
    $italic = "$e[3m"
    $bolditalic = "$e[1;3m"

    # Build non-ASCII sample strings from code points (keeps the file ASCII).
    function U([int[]]$cp) { -join ($cp | ForEach-Object { [char]$_ }) }

    # Latin-1 accented letters.
    $accents = U @(0xC0,0xC1,0xC2,0xC3,0xC4,0xC5,0xC7,0xC8,0xC9,0xCA,0xCB,0xD1,
                   0xD2,0xD3,0xD4,0xD5,0xD6,0xD9,0xDA,0xDB,0xDC,0xDF) + ' ' +
               U @(0xE0,0xE1,0xE2,0xE3,0xE4,0xE5,0xE7,0xE8,0xE9,0xEA,0xEB,0xF1,
                   0xF2,0xF3,0xF4,0xF5,0xF6,0xF9,0xFA,0xFB,0xFC,0xFF)
    # Misc symbols: section, degree, plus-minus, micro, pilcrow, fractions,
    # multiply, divide, copyright, registered, euro, cent, pound, yen.
    $symbols = U @(0xA7,0xB0,0xB1,0xB5,0xB6,0xBC,0xBD,0xBE,0xD7,0xF7,0xA9,0xAE,
                   0x20AC,0xA2,0xA3,0xA5)
    # Box-drawing sample (corners, lines, tees, cross; light and double).
    $box1 = U @(0x250C,0x2500,0x2500,0x252C,0x2500,0x2500,0x2510)
    $box2 = U @(0x2502,0x20,0x20,0x2502,0x20,0x20,0x2502)
    $box3 = U @(0x251C,0x2500,0x2500,0x253C,0x2500,0x2500,0x2524)
    $box4 = U @(0x2514,0x2500,0x2500,0x2534,0x2500,0x2500,0x2518)
    $dbl  = U @(0x2554,0x2550,0x2550,0x2566,0x2550,0x2550,0x2557)
    # Block elements and shades.
    $blocks = U @(0x2588,0x2593,0x2592,0x2591,0x20,0x2580,0x2584,0x258C,0x2590,
                  0x2581,0x2582,0x2583,0x2585,0x2586,0x2587)

    $Host.UI.RawUI.WindowTitle = 'Adobe Courier'
    Clear-Host

    Write-Host 'Adobe Courier'
    Write-Host '============='
    Write-Host ''
    Write-Host "${reset}Regular      ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    Write-Host "${bold}Bold         ABCDEFGHIJKLMNOPQRSTUVWXYZ${reset}"
    Write-Host "${italic}Italic       abcdefghijklmnopqrstuvwxyz${reset}"
    Write-Host "${bolditalic}Bold Italic  abcdefghijklmnopqrstuvwxyz${reset}"
    Write-Host ''
    Write-Host "${reset}Digits       0123456789"
    Write-Host 'Punctuation  . , ; : ! ? ... " '''
    Write-Host 'Symbols      < = > + - * / \ | ~ ^ @ # $ % & _'
    Write-Host 'Brackets     ( ) [ ] { }'
    Write-Host "Latin-1      $accents"
    Write-Host "More         $symbols"
    Write-Host ''
    Write-Host "${reset}The quick brown fox jumps over the lazy dog"
    Write-Host "${bold}The quick brown fox jumps over the lazy dog${reset}"
    Write-Host "${italic}The quick brown fox jumps over the lazy dog${reset}"
    Write-Host ''
    Write-Host "x = (a + b) * c / d - e;   ${italic}# monospace alignment${reset}"
    Write-Host "${bold}if (count >= 100)${reset} { return count << 2; }"
    Write-Host ''
    Write-Host "  $box1      $dbl"
    Write-Host "  $box2      $blocks"
    Write-Host "  $box3"
    Write-Host "  $box4"
}
finally {
    # Always wait before exiting so the window stays open for a screenshot,
    # even if the body above raised an error. Runs for every start method
    # (double-click, right-click "Run with PowerShell", or from a terminal).
    Write-Host ''
    Write-Host 'Press any key to exit...' -NoNewline
    try {
        if ($Host.Name -eq 'ConsoleHost' -and -not [Console]::IsInputRedirected) {
            [void][Console]::ReadKey($true)
        } else {
            [void](Read-Host)
        }
    } catch {
        [void](Read-Host)
    }
    Write-Host ''
}
