# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions. Está hecho
con HTML semántico y CSS, sin frameworks ni dependencias de JavaScript.

## Páginas

- `index.html`: inicio, presentación de la agencia, servicios destacados y
  llamadas a la acción.
- `servicios.html`: catálogo de servicios y detalle de gestión de redes y
  producción audiovisual.
- `nosotros.html` y `contacto.html`: enlaces previstos en la navegación; estas
  páginas todavía no están creadas.

## Diseño

- Colores de marca definidos como variables CSS en `:root`.
- Tipografías Playfair Display e Inter, cargadas desde Google Fonts.
- Diseño adaptable a móvil y escritorio.
- Logotipo original de Oasis Promotions y los iconos SVG de servicios y
  navegación guardados localmente en `img/`.
- El arte del hero incluye una tarjeta de contenido flotante con el icono SVG
  local `icon-content.svg`; la animación se detiene si se prefiere movimiento
  reducido y la tarjeta se oculta en pantallas pequeñas.
- En la tarjeta gráfica del inicio, las letras alternan automáticamente entre
  “Ideas que conectan”, “Oasis Promotions” y “HOLA”. Si el dispositivo tiene
  activada la preferencia de movimiento reducido, se muestra “Ideas que
  conectan” sin animación.

## Ejecutar localmente

Abre `index.html` directamente en un navegador o usa la extensión Live Server
de VS Code desde esta carpeta. Se requiere conexión a internet para cargar las
tipografías de Google Fonts.

## Archivos

```text
landing-page/
├── index.html
├── servicios.html
├── style.css
├── img/
│   ├── oasis-logo-white.png
│   ├── icon-arrow-right.svg
│   ├── icon-content.svg
│   ├── icon-social-management.svg
│   ├── icon-audiovisual.svg
│   ├── icon-identity.svg
│   └── icon-marketing.svg
└── README.md
```
