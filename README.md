# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions. Está hecho
con HTML semántico y CSS, sin frameworks ni dependencias de JavaScript.

## Páginas

- `index.html`: inicio, presentación de la agencia, servicios destacados y
  llamadas a la acción.
- `servicios.html`: catálogo de servicios, detalle de gestión de redes y
  producción audiovisual, y secciones completas de Gestión de Redes Sociales
  (`#gestion-redes`), Producción audiovisual (`#produccion-audiovisual`) y
  Diseño de identidad visual (`#diseno-identidad`).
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
- La sección de Gestión de Redes Sociales incluye la imagen
  `img/seccion_redes_00.png` junto a las fichas de Facebook, Instagram y
  WhatsApp, cada una con su icono de marca.
- La sección de Producción audiovisual (`#produccion-audiovisual`) muestra dos
  reels en formato vertical con controles nativos y pósteres ligeros
  (`producc_audiovisual_01.mp4` y `producc_audiovisual_02.mp4`). Se reproducen
  automáticamente en silencio, primero el 01 y después el 02 (hasta el segundo
  22) en bucle, salvo con `prefers-reduced-motion`. La imagen de redes y los
  reels llevan sombra para dar profundidad.
- La sección de Diseño de identidad visual incluye la lista de entregables y
  un carrusel infinito con las ocho piezas `identidad_01.png` a
  `identidad_08.png`, mostrando cuatro a la vez en escritorio y tablet (dos en
  móvil), con bordes suavizados y sombras limpias. Se detiene con
  `prefers-reduced-motion`.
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

- `.mcp.json` configura Figma y Context7 para Copilot, usando los servidores
  remotos oficiales y sin guardar credenciales.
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
│   ├── icon-instagram.svg
│   ├── icon-facebook.svg
│   ├── icon-whatsapp.svg
│   ├── seccion_redes_00.png
│   ├── producc_audiovisual_01.mp4
│   ├── producc_audiovisual_01_poster.jpg
│   ├── producc_audiovisual_02.mp4
│   ├── producc_audiovisual_02_poster.jpg
│   ├── identidad_01.png
│   ├── identidad_02.png
│   ├── identidad_03.png
│   ├── identidad_04.png
│   ├── identidad_05.png
│   ├── identidad_06.png
│   ├── identidad_07.png
│   └── identidad_08.png
└── visual/
    ├── Logo sin fondos.png
    ├── Logo sin fondos2.png
    └── visual-marca.jpeg
```
