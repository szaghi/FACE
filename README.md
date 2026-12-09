<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"  srcset="docs/public/logo-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/public/logo.svg">
  <img src="docs/public/logo.svg" alt="FACE, the code column of colors_samples stamped as a column of seals" width="320">
</picture>

#### *ANSI colors and styles for Fortran strings, in one function*

### **F**ortran **A**nsi **C**olors and Styles **E**nvironment

> A KISS pure Fortran 2008+ library for colorizing and stylizing strings with ANSI escape codes: one `pure` function,
> named colors or 24-bit `#rrggbb`, the standard styles, no dependencies.

[![Version](https://img.shields.io/github/v/release/szaghi/FACE?label=version)](https://github.com/szaghi/FACE/releases)
[![CI](https://github.com/szaghi/FACE/actions/workflows/ci.yml/badge.svg)](https://github.com/szaghi/FACE/actions/workflows/ci.yml)
[![Fortran](https://img.shields.io/badge/Fortran-modern-734f96?logo=fortran&logoColor=white)](https://fortran-lang.org/)
[![License: GPL v3](https://img.shields.io/badge/license-GPL%20v3-blue)](LICENSE.gpl3.md)
[![License: BSD-2](https://img.shields.io/badge/license-BSD--2--Clause-blue)](LICENSE.bsd-2.md)
[![License: BSD-3](https://img.shields.io/badge/license-BSD--3--Clause-blue)](LICENSE.bsd-3.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE.mit.md)

<div>
<table>
<tr>
<td><b>🎨 Simple API</b><br><sub>One function, <code>colorize(string, color_fg, color_bg, style)</code>, covers everything: <code>pure</code>, every argument but the string optional, an allocatable string back. <a href="https://szaghi.github.io/FACE/guide/usage">Usage</a></sub></td>
<td><b>🌈 Foreground colors</b><br><sub>Named colors and their intense variants, or 24-bit RGB as <code>#rrggbb</code>, for the text itself; the names in any case. <a href="https://szaghi.github.io/FACE/guide/features#available-colors-and-styles">Colors and styles</a></sub></td>
</tr>
<tr>
<td><b>🖌️ Background colors</b><br><sub>The same names and RGB values, laid behind the text. <a href="https://szaghi.github.io/FACE/guide/features#available-colors-and-styles">Colors and styles</a></sub></td>
<td><b>✨ Text styles</b><br><sub>Bold, italics, underline, inverse, strikethrough, framed, encircled and overlined, each with its <code>_off</code>. <a href="https://szaghi.github.io/FACE/guide/features#available-colors-and-styles">Colors and styles</a></sub></td>
</tr>
<tr>
<td><b>🔢 Plain ANSI codes</b><br><sub>Every color and style is a standard ANSI SGR sequence: 30–39 and 90–97 for the text, 40–49 and 100–107 behind it, 38;2 and 48;2 for <code>#rrggbb</code>. <a href="https://szaghi.github.io/FACE/api/">API</a></sub></td>
<td><b>🖨️ Samples included</b><br><sub><code>call colors_samples</code> and <code>call styles_samples</code> print every color and style with its code. <a href="https://szaghi.github.io/FACE/guide/usage">Usage</a></sub></td>
</tr>
<tr>
<td><b>⚡ Pure Fortran</b><br><sub>Fortran 2008+ standard compliant, no external dependencies; where the compiler has the ISO 10646 kind, <code>colorize</code> takes UCS4 strings too. Built with FoBiS, fpm or CMake. <a href="https://szaghi.github.io/FACE/guide/install">Installation</a></sub></td>
<td><b>🔓 Free &amp; Open Source</b><br><sub>Multi-licensed: GPLv3 for FOSS projects, BSD 2/3-Clause or MIT for commercial use. Any contributor is welcome. <a href="https://szaghi.github.io/FACE/guide/contributing">Contributing</a></sub></td>
</tr>
</table>
</div>

<table>
<tr>
<td width="33%"><a href="https://szaghi.github.io/FACE/guide/usage"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/message-dark.svg"><img src="docs/public/gallery/message.svg" alt="The Quick start's program run in a terminal: a red underlined error, a blue suggestion, a speed in #rrggbb colors on a dark background"></picture></a><br><sub><b>A message</b>: named colors, a style and 24-bit colors in four lines</sub></td>
<td width="33%"><a href="https://szaghi.github.io/FACE/guide/features"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/colors-dark.svg"><img src="docs/public/gallery/colors.svg" alt="The output of colors_samples: the 17 foreground and the 17 background colors, each name drawn in its color, with its ANSI code"></picture></a><br><sub><b>Every color</b>: <code>colors_samples</code>, foreground and background</sub></td>
<td width="33%"><a href="https://szaghi.github.io/FACE/guide/features"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/public/gallery/styles-dark.svg"><img src="docs/public/gallery/styles.svg" alt="The output of styles_samples: the 16 styles, each name drawn in its style, with its ANSI code"></picture></a><br><sub><b>Every style</b>: <code>styles_samples</code>, each with its code</sub></td>
</tr>
</table>

**[Full documentation](https://szaghi.github.io/FACE/)**: [start](https://szaghi.github.io/FACE/guide/) · [installation](https://szaghi.github.io/FACE/guide/install) · [usage](https://szaghi.github.io/FACE/guide/usage) · [features](https://szaghi.github.io/FACE/guide/features) · [API](https://szaghi.github.io/FACE/api/)

</div>

---

## Quick start

```bash
git clone https://github.com/szaghi/FACE && cd FACE
fobis build --mode face-static-gnu                          # lib/libface.a, the module in lib/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh   # the 5 test programs
```

or download and build it in one line, with the latest release's installer (it installs into `~/.local`; the
[installation page](https://szaghi.github.io/FACE/guide/install) has its options):

```bash
curl -fsSL https://github.com/szaghi/FACE/releases/latest/download/install.sh | bash
```

as a FoBiS dependency, in the `fobos` of your project (then `fobis fetch && fobis build`; FACE has no dependencies of
its own):

```ini
[dependencies]
deps_dir = src/third_party
FACE     = https://github.com/szaghi/FACE :: branch=master
```

or as an fpm dependency, in your `fpm.toml`:

```toml
[dependencies]
FACE = { git = "https://github.com/szaghi/FACE", branch = "master" }
```

A message in named colors, a style and 24-bit colors (the program of the gallery's first window):

```fortran
use face
character(len=:), allocatable :: error_message

error_message = colorize('error:', color_fg='red', style='underline_on')//' file not found!'
print '(A)', error_message
print '(A)', colorize('suggestion: check your configuration', color_fg='blue')
print '(A)', colorize('188', color_fg='#2EF5C0')//colorize(' km/h', color_fg='#FFB000', color_bg='#101010')
print '(A)', colorize('Hello', color_fg='red')//colorize(' World', color_fg='blue', style='underline_on')
```

The [guide](https://szaghi.github.io/FACE/guide/usage) shows the usage and lists every color and style; the
[API](https://szaghi.github.io/FACE/api/) documents the module.

## Usage

FACE exposes three procedures: `colorize`, the main function; `colors_samples` and `styles_samples`, which print every
color and every style, with its code, to the standard output.

```fortran
pure function colorize(string, color_fg, color_bg, style) result(colorized)
  character(len=*), intent(in)           :: string    ! Input string.
  character(len=*), intent(in), optional :: color_fg  ! Foreground color definition.
  character(len=*), intent(in), optional :: color_bg  ! Background color definition.
  character(len=*), intent(in), optional :: style     ! Style definition.
  character(len=:), allocatable          :: colorized ! Colorized string.
end function colorize
```

A color is one of the names (`red`, `green_intense`, ...) or a 24-bit RGB value `#rrggbb`, written as the SGR sequence
`ESC[38;2;r;g;bm` (foreground) or `ESC[48;2;r;g;bm` (background); most modern terminals show 24-bit colors, one that
does not may approximate or ignore them. Colors and styles are case **insensitive**. No warning is returned for an
unrecognized value (a malformed `#rrggbb` included): the color or style is simply not applied.

## Authors

**[Stefano Zaghi](https://github.com/szaghi)**
> *Chief Yak Shaver & Serial Library Resurrector* — put seventeen colors and sixteen styles behind one function, then wrote two more to print every one of them

## License

FACE is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
