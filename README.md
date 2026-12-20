# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions. Está hecho
con HTML semántico y CSS, sin frameworks ni dependencias de JavaScript.

> **Estado:** en preparación. Los assets de marca y los tokens de diseño ya
> están listos, pero las páginas HTML descritas abajo todavía no se han
> maquetado.

## Páginas

- `index.html`: inicio, presentación de la agencia, servicios destacados y
  llamadas a la acción.
- `servicios.html`: catálogo de servicios y detalle de gestión de redes y
  producción audiovisual.
- `nosotros.html`: presentación de la agencia y su enfoque de trabajo.
- `contacto.html`: correo, teléfono y perfil oficial de Instagram.

## Diseño

- Colores de marca definidos como variables CSS en `:root`.
- Tipografías Playfair Display e Inter, cargadas desde Google Fonts.
- Diseño adaptable a móvil y escritorio.
- Paleta visual de marca (azul `#03BEFD`, amarillo `#FFD248` y blanco),
  definida como variables CSS en `style.css`. Los originales del logotipo
  están en `visual/` y las versiones optimizadas en `img/`: blanca para
  fondos azules u oscuros, y azul y oscura para fondos claros.
- Jerarquía de color: blanco para dar aire al contenido, azul para identidad y
  llamadas principales, amarillo para acentos; negro se reserva para texto
  legible y detalles puntuales.
- Iconos SVG de servicios y navegación guardados localmente en `img/`, con
  `stroke="currentColor"` para heredar el color del texto. El favicon está en
  `img/favicon.png`.
- `scripts/prepare_assets.py` regenera los logos optimizados y el favicon a
  partir de `visual/Logo sin fondos.png`.
- El arte del hero incluye una tarjeta de contenido flotante con el icono SVG
  local `icon-content.svg`; la animación se detiene si se prefiere movimiento
  reducido y la tarjeta se oculta en pantallas pequeñas.
- En la tarjeta gráfica del inicio, las letras alternan automáticamente entre
  “Ideas que conectan”, “Oasis Promotions” y “HOLA”. Si el dispositivo tiene
  activada la preferencia de movimiento reducido, se muestra “Ideas que
  conectan” sin animación.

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
├── style.css           # tokens de diseño (pendiente de maquetar)
├── scripts/
│   └── prepare_assets.py
├── img/
│   ├── favicon.png
│   ├── logo-oasis-blanco.png
│   ├── logo-oasis-azul.png
│   ├── logo-oasis-oscuro.png
│   ├── icon-arrow-right.svg
│   ├── icon-content.svg
│   ├── icon-social-management.svg
│   ├── icon-audiovisual.svg
│   ├── icon-identity.svg
│   └── icon-marketing.svg
├── visual/
│   ├── Logo sin fondos.png
│   ├── Logo sin fondos2.png
│   └── visual-marca.jpeg
└── (pendiente: index.html, servicios.html, nosotros.html, contacto.html)
```
