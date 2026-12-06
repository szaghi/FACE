import { defineConfig } from 'vitepress'
import apiSidebar from '../api/_sidebar.json'

export default defineConfig({
  base: '/FACE/',
  title: 'FACE Documentation',
  description: 'Fortran Ansi Colors (and Styles) Environment',
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/FACE/favicon.svg' }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '32x32', href: '/FACE/favicon-32.png' }],
    ['link', { rel: 'icon', type: 'image/png', sizes: '16x16', href: '/FACE/favicon-16.png' }],
    ['link', { rel: 'alternate icon', href: '/FACE/favicon.ico' }],
    ['link', { rel: 'apple-touch-icon', sizes: '180x180', href: '/FACE/apple-touch-icon.png' }],
    ['meta', { name: 'theme-color', content: '#f3ede1', media: '(prefers-color-scheme: light)' }],
    ['meta', { name: 'theme-color', content: '#0e1116', media: '(prefers-color-scheme: dark)' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    ['link', { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@800&family=Inter:wght@400;500;600&family=JetBrains+Mono&display=swap' }],
  ],
  // the Open Graph card: the preview social sites and chats show for a link to these pages; the image,
  // docs/public/og.png, is made by scripts/og_card.py (and is also the GitHub social preview)
  transformHead({ pageData, siteData }) {
    const site = `https://szaghi.github.io${siteData.base}`
    const page = pageData.relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '.html')
    const title = pageData.title && pageData.title !== siteData.title ? `${pageData.title} | ${siteData.title}` : siteData.title
    return [
      ['meta', { property: 'og:type', content: 'website' }],
      ['meta', { property: 'og:site_name', content: siteData.title }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: pageData.description || siteData.description }],
      ['meta', { property: 'og:url', content: site + page }],
      ['meta', { property: 'og:image', content: `${site}og.png` }],
      ['meta', { property: 'og:image:width', content: '1280' }],
      ['meta', { property: 'og:image:height', content: '640' }],
      ['meta', { property: 'og:image:alt', content: `${siteData.title}: ${siteData.description}` }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
    ]
  },
  markdown: {
    math: true,
    languages: ['fortran-free-form', 'fortran-fixed-form'],
    languageAlias: {
      'fortran': 'fortran-free-form',
      'f90': 'fortran-free-form',
      'f95': 'fortran-free-form',
      'f03': 'fortran-free-form',
      'f08': 'fortran-free-form',
      'f77': 'fortran-fixed-form',
    },
  },
  themeConfig: {
    logo: { light: '/logo-nav.svg', dark: '/logo-nav-dark.svg', alt: 'FACE' },
    siteTitle: 'FACE',
    nav: [
      { text: 'Home', link: '/' },
      {
        text: 'Guide',
        items: [
          { text: 'About', link: '/guide/' },
          { text: 'Features', link: '/guide/features' },
          { text: 'Installation', link: '/guide/install' },
          { text: 'Usage', link: '/guide/usage' },
          { text: 'Contributing', link: '/guide/contributing' },
          { text: 'Changelog', link: '/guide/changelog' },
        ],
      },
      { text: 'API', link: '/api/' },
    ],
    sidebar: {
      '/guide/': [
        {
          text: 'Introduction',
          items: [
            { text: 'About', link: '/guide/' },
            { text: 'Features', link: '/guide/features' },
          ],
        },
        {
          text: 'Getting Started',
          items: [
            { text: 'Installation', link: '/guide/install' },
            { text: 'Usage', link: '/guide/usage' },
          ],
        },
        {
          text: 'Project',
          items: [
            { text: 'Contributing', link: '/guide/contributing' },
            { text: 'Changelog', link: '/guide/changelog' },
          ],
        },
      ],
      '/api/': [
        {
          text: 'API Reference',
          items: [
            { text: 'Overview', link: '/api/' },
          ],
        },
        ...apiSidebar,
      ],
    },
    search: {
      provider: 'local',
    },
  },
  vite: {
    // Build with an explicit modern JS target so the docs compile regardless of
    // which mermaid/vitepress/esbuild versions npm resolves. Vite's default
    // es2020 target forces esbuild to down-level modern syntax (e.g. the
    // destructuring mermaid 11.16+ emits), which it refuses to do and the build
    // dies. es2022 needs no lowering and is within VitePress's browser floor.
    build: {
      target: 'es2022',
    },
  },
})
