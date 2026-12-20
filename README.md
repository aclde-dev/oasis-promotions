# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions. Está hecho
con HTML semántico y CSS, sin frameworks ni dependencias de JavaScript.

## Páginas

- `index.html`: inicio, presentación de la agencia, servicios destacados y
  llamadas a la acción.
- `servicios.html`: catálogo de servicios y detalle de gestión de redes y
  producción audiovisual.
- `nosotros.html`: presentación de la agencia y su enfoque de trabajo.
- `contacto.html`: correo, teléfono y perfil oficial de Instagram. Los datos
  de contacto figuran como «Dato por confirmar» a la espera de los datos
  reales.

## Diseño

- Paleta de marca definida como variables CSS en `:root`: azul `#03BEFD`,
  amarillo `#FBE693`, blanco `#FFFFFF`, azul oscuro `#091E2D`, gris de
  sección `#F7FAFA`, azul claro `#EFFAFF`, tarjeta oscura `#123343`, texto
  principal `#091E2D`, texto secundario `#425864`, borde `#D6E3E8`, hielo
  `#BDDFEB` y cielo `#9CE8FF`.
- Tipografías Playfair Display (titulares, con cursivas de acento) e Inter
  (texto), cargadas desde Google Fonts.
- Diseño adaptable a móvil, tablet y escritorio, con menú superior que se
  reorganiza en dos filas en pantallas pequeñas.
- Logotipos en `img/`, derivados de los originales en `visual/`:
  - Versión completa con símbolo, logotipo y tagline: `logo-oasis-blanco.png`,
    `logo-oasis-azul.png` y `logo-oasis-oscuro.png` (1664×676). Se usa en la
    tarjeta del hero y en el pie.
  - Versión compacta sin tagline: `logo-oasis-*-compacto.png` (1664×570). Se
    usa en la cabecera.
- Iconos SVG locales en `img/` en azul oscuro (`#091E2D`), incrustados como
  `<img>` para que funcionen también al abrir los archivos con `file://`.
  Modificadores `icono--diagonal` e `icono--derecha` para las flechas.
- `scripts/prepare_assets.py` regenera los logotipos (completos y compactos),
  sus variantes de color y el favicon a partir de `visual/Logo sin fondos.png`.
- El arte del hero incluye una tarjeta flotante «Contenido» con el icono SVG
  local `icon-content.svg`; se oculta en pantallas pequeñas y su animación se
  detiene con `prefers-reduced-motion`.
- En la tarjeta gráfica del inicio, el texto alterna automáticamente entre
  «Ideas que conectan», «Oasis Promotions» y «HOLA». Con movimiento reducido se
  muestra «Ideas que conectan» sin animación.
- Accesibilidad: HTML semántico, enlace «Saltar al contenido», foco visible,
  estados `aria-current` en la navegación y textos alternativos en las
  imágenes relevantes.

## Servidores MCP

- `opencode.json` configura Context7 para OpenCode. Las credenciales OAuth se
  guardan fuera del proyecto.
- Al cargar la configuración, completa la autorización OAuth que solicite cada
  servicio. El servidor remoto de Figma puede responder con error 451 según la
  ubicación de la red; en ese caso hay que usar el servidor local de Figma
  Desktop o exportar los diseños como imágenes.

## Ejecutar localmente

Abre `index.html` directamente en un navegador o usa la extensión Live Server
de VS Code desde esta carpeta. Se requiere conexión a internet para cargar las
tipografías de Google Fonts.

## Archivos

```text
Oasis/
├── README.md
├── .gitignore
├── .mcp.json           # MCP para Copilot (Figma y Context7)
├── opencode.json       # MCP para OpenCode (Context7)
├── index.html
├── servicios.html
├── nosotros.html
├── contacto.html
├── style.css
├── scripts/
│   └── prepare_assets.py
├── img/
│   ├── favicon.png
│   ├── logo-oasis-blanco.png
│   ├── logo-oasis-azul.png
│   ├── logo-oasis-oscuro.png
│   ├── logo-oasis-blanco-compacto.png
│   ├── logo-oasis-azul-compacto.png
│   ├── logo-oasis-oscuro-compacto.png
│   ├── icon-arrow-right.svg
│   ├── icon-arrow-up-right.svg
│   ├── icon-content.svg
│   ├── icon-social-management.svg
│   ├── icon-audiovisual.svg
│   ├── icon-identity.svg
│   ├── icon-marketing.svg
│   ├── icon-mail.svg
│   ├── icon-phone.svg
│   └── icon-instagram.svg
└── visual/
    ├── Logo sin fondos.png
    ├── Logo sin fondos2.png
    └── visual-marca.jpeg
```

## servicios
Gestión integral de redes sociales
Planificamos, producimos y publicamos contenido para tus redes sociales. Analizamos tu audiencia, definimos una estrategia según tus objetivos y editamos contenido adaptado a los formatos y tendencias de cada plataforma.
Visitamos tu negocio dos veces al mes para planificar el contenido.
    • Facebook. Realizamos de 3 a 4 publicaciones semanales y compartimos contenido en más de 60 grupos relevantes.
    • Instagram. Realizamos de 3 a 4 publicaciones semanales y publicamos 3 historias diarias.
    • WhatsApp. Compartimos contenido en grupos relevantes. Si tu negocio lo necesita, creamos un grupo propio y lo actualizamos por las mañanas. 

## Producción audiovisual
Planificamos, grabamos y editamos reels y videos promocionales según tus objetivos y tu audiencia. Adaptamos cada pieza a los formatos de las plataformas donde se publicará.

## Diseño de identidad visual
Definimos los elementos visuales que permiten reconocer tu marca en los materiales de tu negocio.
    • Diseño de logotipo
    • Paleta de colores
    • Tipografías
    • Elementos gráficos
    • Aplicaciones en soportes como tarjetas y papelería