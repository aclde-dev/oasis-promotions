# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions. Está hecho
con HTML semántico y CSS, sin frameworks ni dependencias de JavaScript.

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
- Paleta visual de marca (azul `#03BEFD`, amarillo `#FBE693` y blanco) y
  logotipo actualizado en `visual/`.
- Jerarquía de color: blanco para dar aire al contenido, azul para identidad y
  llamadas principales, amarillo para acentos; negro se reserva para texto
  legible y detalles puntuales.
- Iconos SVG de servicios y navegación guardados localmente en `img/`.
- El arte del hero incluye una tarjeta de contenido flotante con el icono SVG
  local `icon-content.svg`; la animación se detiene si se prefiere movimiento
  reducido y la tarjeta se oculta en pantallas pequeñas.
- En la tarjeta gráfica del inicio, las letras alternan automáticamente entre
  “Ideas que conectan”, “Oasis Promotions” y “HOLA”. Si el dispositivo tiene
  activada la preferencia de movimiento reducido, se muestra “Ideas que
  conectan” sin animación.

## Servidores MCP

- `.mcp.json` configura Figma y Context7 para este proyecto, usando los
  servidores remotos oficiales y sin guardar credenciales.
- Al cargar la configuración en Copilot, inicia los servidores y completa la
  autorización OAuth que solicite cada servicio.

## Ejecutar localmente

Abre `index.html` directamente en un navegador o usa la extensión Live Server
de VS Code desde esta carpeta. Se requiere conexión a internet para cargar las
tipografías de Google Fonts.

## Archivos

```text
landing-page/
├── index.html
├── .mcp.json
├── servicios.html
├── nosotros.html
├── contacto.html
├── style.css
├── img/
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
└── README.md
```
