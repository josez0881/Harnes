// Configuración de referencia (Docusaurus 3). Dos instancias del plugin de docs:
//   docs-tecnica/  -> /tecnica   (preset classic)
//   docs-usuario/  -> /usuario   (segunda instancia, id 'usuario')
// Sidebars autogenerados desde carpetas, _category_.json y sidebar_position.
// La misma carpeta se abre como bóveda de Obsidian: ver README.md.

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Documentación del sistema', // [POR CONFIGURAR: usar "sistema" de fuente.json]
  url: 'https://example.com', // [POR CONFIGURAR: URL donde se publique]
  baseUrl: '/',
  onBrokenLinks: 'throw',
  i18n: { defaultLocale: 'es', locales: ['es'] },

  markdown: {
    format: 'detect', // .md = CommonMark (compatible con Obsidian); solo .mdx usaría MDX
    mermaid: true,
  },
  themes: ['@docusaurus/theme-mermaid'],

  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs-tecnica',
          routeBasePath: 'tecnica',
          // sin sidebarPath: sidebar autogenerado
        },
        blog: false,
      },
    ],
  ],

  plugins: [
    [
      '@docusaurus/plugin-content-docs',
      {
        id: 'usuario',
        path: 'docs-usuario',
        routeBasePath: 'usuario',
      },
    ],
  ],

  themeConfig: {
    navbar: {
      title: 'Documentación',
      items: [
        { to: '/tecnica/intro', label: 'Técnica', position: 'left' },
        { to: '/usuario/intro', label: 'Usuario', position: 'left' },
      ],
    },
  },
};

export default config;
