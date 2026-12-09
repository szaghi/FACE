---
layout: home

hero:
  name: FACE
  text: ANSI colors and styles for Fortran strings, in one function
  tagline: "Fortran Ansi Colors and Styles Environment: A KISS pure Fortran 2008+ library for colorizing and stylizing strings with ANSI escape codes: one pure function, named colors or 24-bit #rrggbb, the standard styles, no dependencies."
  image:
    light: /logo.svg
    dark: /logo-dark.svg
    alt: FACE (Fortran Ansi Colors and Styles Environment), the code column of colors_samples stamped as a column of seals
  actions:
    - theme: brand
      text: Quick start
      link: /guide/
    - theme: alt
      text: API
      link: /api/
    - theme: alt
      text: Usage
      link: /guide/usage
    - theme: alt
      text: Features
      link: /guide/features
    - theme: alt
      text: View on GitHub
      link: https://github.com/szaghi/FACE

features:
  - icon:
      light: /icons/colorize.svg
      dark: /icons/colorize-dark.svg
      width: 44
      height: 44
    title: Simple API
    details: "One function, colorize(string, color_fg, color_bg, style), covers everything: pure, every argument but the string optional, an allocatable string back."
    link: /guide/usage
    linkText: Usage
  - icon:
      light: /icons/foreground.svg
      dark: /icons/foreground-dark.svg
      width: 44
      height: 44
    title: Foreground colors
    details: "Named colors and their intense variants, or 24-bit RGB as #rrggbb, for the text itself; the names in any case."
    link: /guide/features#available-colors-and-styles
    linkText: Colors and styles
  - icon:
      light: /icons/background.svg
      dark: /icons/background-dark.svg
      width: 44
      height: 44
    title: Background colors
    details: "The same names and RGB values, laid behind the text."
    link: /guide/features#available-colors-and-styles
    linkText: Colors and styles
  - icon:
      light: /icons/styles.svg
      dark: /icons/styles-dark.svg
      width: 44
      height: 44
    title: Text styles
    details: "Bold, italics, underline, inverse, strikethrough, framed, encircled and overlined, each with its _off."
    link: /guide/features#available-colors-and-styles
    linkText: Colors and styles
  - icon:
      light: /icons/ansi-codes.svg
      dark: /icons/ansi-codes-dark.svg
      width: 44
      height: 44
    title: Plain ANSI codes
    details: "Every color and style is a standard ANSI SGR sequence: 30–39 and 90–97 for the text, 40–49 and 100–107 behind it, 38;2 and 48;2 for #rrggbb."
    link: /api/
    linkText: API
  - icon:
      light: /icons/samples.svg
      dark: /icons/samples-dark.svg
      width: 44
      height: 44
    title: Samples included
    details: "call colors_samples and call styles_samples print every color and style with its code."
    link: /guide/usage
    linkText: Usage
  - icon:
      light: /icons/pure-fortran.svg
      dark: /icons/pure-fortran-dark.svg
      width: 44
      height: 44
    title: Pure Fortran
    details: "Fortran 2008+ standard compliant, no external dependencies; where the compiler has the ISO 10646 kind, colorize takes UCS4 strings too. Built with FoBiS, fpm or CMake."
    link: /guide/install
    linkText: Installation
  - icon:
      light: /icons/multi-licensed.svg
      dark: /icons/multi-licensed-dark.svg
      width: 44
      height: 44
    title: Free & Open Source
    details: "Multi-licensed: GPLv3 for FOSS projects, BSD 2/3-Clause or MIT for commercial use. Any contributor is welcome."
    link: /guide/contributing
    linkText: Contributing
---

<script setup>
import { VPTeamMembers } from 'vitepress/theme-without-fonts'

const authors = [
  {
    avatar: 'https://github.com/szaghi.png',
    name: 'Stefano Zaghi',
    title: 'Chief Yak Shaver & Serial Library Resurrector',
    desc: 'Put seventeen colors and sixteen styles behind one function, then wrote two more to print every one of them.',
    links: [{ icon: 'github', link: 'https://github.com/szaghi' }],
  },
]
</script>

## Quick start

::: code-group

```bash [build]
git clone https://github.com/szaghi/FACE && cd FACE
fobis build --mode face-static-gnu                          # lib/libface.a, the module in lib/mod
fobis build --mode tests-gnu && bash scripts/run_tests.sh   # the 5 test programs
```

```bash [installer]
# the latest release, installed into ~/.local; the options are on the installation page
curl -fsSL https://github.com/szaghi/FACE/releases/latest/download/install.sh | bash
```

```ini [fobos]
# in the fobos of your project, then fobis fetch && fobis build; FACE has no dependencies of its own
[dependencies]
deps_dir = src/third_party
FACE     = https://github.com/szaghi/FACE :: branch=master
```

```toml [fpm.toml]
[dependencies]
FACE = { git = "https://github.com/szaghi/FACE", branch = "master" }
```

:::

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

The [usage](/guide/usage) page shows the API, the [features](/guide/features) page lists every color and style, the
[installation](/guide/install) page every way to build FACE; the [API](/api/) documents the module.

## Gallery

What FACE prints, run on the CPU with gfortran: `scripts/gallery.sh` builds the library, runs the Quick start's program
and the two samples, and renders these windows from their output.

<div class="face-gallery">

<figure>

[![The Quick start's program run in a terminal: a red underlined error, a blue suggestion, a speed in #rrggbb colors on a dark background](/gallery/message.svg){.light-only}![The Quick start's program run in a terminal: a red underlined error, a blue suggestion, a speed in #rrggbb colors on a dark background](/gallery/message-dark.svg){.dark-only}](/guide/usage)

<figcaption>

**[A message](/guide/usage)**: named colors, a style and 24-bit colors in four lines.

</figcaption>
</figure>

<figure>

[![The output of colors_samples: the 17 foreground and the 17 background colors, each name drawn in its color, with its ANSI code](/gallery/colors.svg){.light-only}![The output of colors_samples: the 17 foreground and the 17 background colors, each name drawn in its color, with its ANSI code](/gallery/colors-dark.svg){.dark-only}](/guide/features)

<figcaption>

**[Every color](/guide/features)**: `call colors_samples`, each name in its color for the text and behind it, with its
code.

</figcaption>
</figure>

<figure>

[![The output of styles_samples: the 16 styles, each name drawn in its style, with its ANSI code](/gallery/styles.svg){.light-only}![The output of styles_samples: the 16 styles, each name drawn in its style, with its ANSI code](/gallery/styles-dark.svg){.dark-only}](/guide/features)

<figcaption>

**[Every style](/guide/features)**: `call styles_samples`, each name in its style, with its code.

</figcaption>
</figure>

</div>

## Authors

<VPTeamMembers size="medium" :members="authors" />

Contributions are welcome: see the [Contributing](/guide/contributing) page.

## License

FACE is available under your choice of license:

| License | SPDX | File |
|---|---|---|
| GNU General Public License v3 | `GPL-3.0-or-later` | [LICENSE.gpl3.md](https://github.com/szaghi/FACE/blob/master/LICENSE.gpl3.md) |
| BSD 2-Clause | `BSD-2-Clause` | [LICENSE.bsd-2.md](https://github.com/szaghi/FACE/blob/master/LICENSE.bsd-2.md) |
| BSD 3-Clause | `BSD-3-Clause` | [LICENSE.bsd-3.md](https://github.com/szaghi/FACE/blob/master/LICENSE.bsd-3.md) |
| MIT | `MIT` | [LICENSE.mit.md](https://github.com/szaghi/FACE/blob/master/LICENSE.mit.md) |

© [Stefano Zaghi](https://github.com/szaghi)
