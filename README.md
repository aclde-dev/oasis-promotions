# Oasis Promotions

Sitio web multipágina para la agencia creativa Oasis Promotions.

## Páginas

- `index.html`: inicio, presentación de la agencia, servicios destacados y
  llamadas a la acción.
- `servicios.html`: catálogo de servicios y detalle de gestión de redes y
  producción audiovisual.
- `nosotros.html`: presentación de la agencia y su enfoque de trabajo.
- `planes.html`: cuatro opciones de creación de contenido y botones de contacto
  con enlaces pendientes de configurar.
- `contacto.html`: redirección de compatibilidad a `planes.html`.

## Stack tecnológico

- **Lenguaje:** HTML5 semántico, CSS3 moderno y JavaScript ES6+.
- **Framework / runtime:** ninguno. El sitio es HTML y CSS estáticos, sin
  bundler, transpilador ni build step: se abre directamente con `file://` o
  con Live Server.
- **Interfaz:** CSS con variables personalizadas, Grid, Flexbox, `clamp()`,
  `aspect-ratio`, `mask-image`, media queries y `prefers-reduced-motion`.
- **JavaScript:** vanilla, embebido en `servicios.html` (reproducción de reels
  con `IntersectionObserver`, carrusel de identidad con pausa). Sin
  dependencias.
- **Tipografías:** Google Fonts (Playfair Display e Inter), cargadas solo con
  los pesos que usa la hoja de estilos.
- **Iconografía:** SVG propios en `img/`, incrustados como `<img>`; sin
  bibliotecas externas.
- **Assets:** `scripts/prepare_assets.py` (Python + Pillow) para derivar
  logotipos y favicon.
- **Datos / backend:** no aplica; es un sitio estático multipágina, sin base
  de datos ni servidor propio.
- **Control de versiones:** Git y GitHub.
- **Tests:** validación manual (HTML, visual en escritorio y móvil, contraste
  y accesibilidad); sin herramientas automatizadas todavía.

No introducir frameworks, bibliotecas o dependencias adicionales sin autorización previa.

## Diseño

- Paleta de marca definida como variables CSS en `:root`: azul `#03BEFD`,
  amarillo `#FBE693`, blanco `#FFFFFF`, azul oscuro `#091E2D`, gris de
  sección `#F7FAFA`, azul claro `#EFFAFF`, tarjeta oscura `#123343`, texto
  principal `#091E2D`, texto secundario `#425864`, borde `#D6E3E8`, hielo
  `#BDDFEB`, cielo `#9CE8FF` y numeración de tarjetas `#5F727D` (contraste AA
  sobre fondos claros).
- Tipografías Playfair Display (titulares, con cursivas de acento) e Inter
  (texto), cargadas desde Google Fonts solo en los pesos que usa la hoja de
  estilos. Escala fluida con `clamp()`, equilibrio de líneas en titulares y
  medidas de lectura contenidas (64–66 caracteres en textos de entrada).
- El texto que estaba a 20 px se amplía a 25 px, también en móvil. Las
  numeraciones breves (por ejemplo, «01») se conservan a 15 px; las etiquetas
  puramente decorativas de las tarjetas de arte mantienen un tamaño proporcional
  a la tarjeta (9 px en móvil).
- Navegación principal a 25 px en escritorio y tablet, y a 20 px en móvil.
  Entre 761 y 860 px la cabecera pasa a dos filas (logo y acción arriba, enlaces
  abajo) para dejar espacio a los enlaces.
- `servicios.html` tiene un riel lateral flotante de solo iconos (a partir de
  1200 px, sección «Menú lateral de secciones») con los iconos de las cuatro
  tarjetas del catálogo: salta de sección en sección, resalta la que se está
  viendo (anillo azul) y aparece con un fundido al bajar, oculto en el inicio.
  La página no cede ninguna columna —el riel se superpone al borde izquierdo—,
  así que la cabecera y el resto de la página quedan alineados con las demás
  secciones; el título de cada sección aparece como etiqueta al pasar el cursor
  o al enfocar el icono.
- Etiquetas de sección editoriales en minúsculas con un guion de marca, sin
  versalitas espaciadas. Los números se reservan para secuencias reales
  (catálogo y método).
- Pie de página común a inicio, servicios y nosotros: logotipo y navegación
  arriba y, debajo, dos columnas con los canales de contacto y la rejilla de
  logotipos de las ocho marcas colaboradoras (`img/logo-cliente-*.jpg`).
  La página de planes incluye botones iconográficos de contacto con enlaces
  pendientes de configurar.
- Diseño adaptable a móvil, tablet y escritorio, con menú superior que se
  reorganiza en dos filas en pantallas pequeñas.
- Ancho de contenido fluido con `--ancho: clamp(1296px, 90vw, 1760px)`: hasta
  1440 px el comportamiento es el mismo de siempre y por encima el contenido
  crece con la ventana en lugar de quedar centrado con márgenes vacíos. En
  pantallas de 1500 px en adelante hay reglas propias (sección «Adaptación a
  pantallas anchas»): las tarjetas de portada y de sección interior crecen en
  proporción, la columna de texto de redes queda limitada a una medida legible,
  los reels de producción audiovisual se agrandan y el texto ocupa el espacio
  sobrante en vez de dejar huecos.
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
- El arte del hero incluye una tarjeta con la pastilla «Contenido» y el icono
  SVG local `icon-content.svg`; se oculta en pantallas pequeñas. El arte
  decorativo del hero y de las cabeceras interiores queda oculto a lectores de
  pantalla con `aria-hidden`.
- En la tarjeta gráfica del inicio, el texto alterna automáticamente entre
  «Ideas que conectan», «Oasis Promotions» y «Hola.». Con movimiento reducido se
  muestra «Ideas que conectan» sin animación.
- `servicios.html` incluye:
  - Gestión de redes sociales con imagen de testimonios y canales de Facebook,
    Instagram y WhatsApp.
  - Producción audiovisual con dos reels verticales mudos que se reproducen en
    secuencia al entrar en pantalla (`IntersectionObserver`); el Reel 02 se
    detiene en el segundo 22 mediante `data-limite`. Con movimiento reducido no
    se inicia la reproducción automática.
  - Diseño de identidad visual con carrusel infinito de 8 piezas (4 visibles en
    escritorio/tablet, 2 en móvil), botón «Pausar/Reanudar», pausa al pasar el
    cursor o enfocar, y desplazamiento manual con `scroll-snap` cuando se pide
    movimiento reducido.
- Las tarjetas de servicio del inicio y del catálogo enlazan a su sección o a
  la página de planes; los estados hover solo se aplican a elementos
  interactivos.
- Accesibilidad: HTML semántico, enlace «Saltar al contenido», foco visible en
  azul oscuro sobre fondos claros y cielo sobre fondos oscuros, estados
  `aria-current` en la navegación, contraste AA en numeración y textos
  secundarios, imágenes diferidas (`loading="lazy"`), vídeos con
  `preload="metadata"` y textos alternativos en las imágenes relevantes.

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
├── opencode.json       # MCP para OpenCode (Context7, configuración local)
├── index.html
├── servicios.html
├── nosotros.html
├── planes.html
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
│   ├── identidad_01.png … identidad_08.png
│   └── logo-cliente-*.jpg
└── visual/            # referencias locales sin versionar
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

## Estrategia de marketing
Creamos un plan a corto y largo plazo para alcanzar objetivos concretos de tu marca.
    • Analizamos el mercado, tu público objetivo y las tendencias del sector.
    • Definimos objetivos medibles.
    • Identificamos los grupos de clientes a los que quieres llegar.
    • Seleccionamos los canales adecuados para comunicarte con tu público y conocer su respuesta.
