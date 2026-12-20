#!/usr/bin/env python3
"""Prepara los assets de marca de Oasis a partir de los originales en visual/.

- Separa el símbolo, el logotipo y el lema del logo original.
- Genera dos lockups: completo (símbolo + Oasis + lema, para pie y panel)
  y compacto (símbolo + Oasis, para la cabecera).
- Genera variantes de color (blanco, azul y oscuro) manteniendo el amarillo.
- Genera un favicon cuadrado con el símbolo de la marca sobre fondo azul.

Uso: python3 scripts/prepare_assets.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SRC_LOGO = ROOT / "visual" / "Logo sin fondos.png"
OUT = ROOT / "img"

# Colores de marca
AZUL = (3, 190, 253)      # #03BEFD
OSCURO = (9, 30, 45)      # #091E2D
# El amarillo real del logo (255, 210, 72) = #FFD248. Se conserva tal cual.
AMARILLO = (255, 210, 72)

PADDING = 32


def _recortar_ajustado(im: Image.Image, caja: tuple[int, int, int, int]) -> Image.Image:
    pieza = im.crop(caja)
    bbox = pieza.getbbox()
    if bbox:
        pieza = pieza.crop(bbox)
    return pieza


def _con_padding(im: Image.Image, padding: int = PADDING) -> Image.Image:
    out = Image.new(
        "RGBA",
        (im.width + 2 * padding, im.height + 2 * padding),
        (0, 0, 0, 0),
    )
    out.paste(im, (padding, padding))
    return out


def _escalar(im: Image.Image, ancho: int) -> Image.Image:
    alto = round(ancho * im.height / im.width)
    return im.resize((ancho, alto), Image.Resampling.LANCZOS)


def _componer_lockup(logo: Image.Image, con_lema: bool) -> Image.Image:
    """Compone el lockup con las proporciones del diseño de la web."""
    # El logo original tiene 2000x2000; estas cajas separan sus piezas.
    simbolo = _recortar_ajustado(logo, (200, 740, 800, 1240))
    logotipo = _recortar_ajustado(logo, (830, 780, 1770, 1120))
    lema = _recortar_ajustado(logo, (850, 1135, 1750, 1195))

    ancho = 1600

    if con_lema:
        ancho_simbolo = round(ancho * 0.385)
        ancho_logotipo = round(ancho * 0.60)
        lema_ancho = round(ancho * 0.83)
    else:
        ancho_simbolo = round(ancho * 0.388)
        ancho_logotipo = round(ancho * 0.597)
        lema_ancho = 0

    sim = _escalar(simbolo, ancho_simbolo)
    tip = _escalar(logotipo, ancho_logotipo)

    alto = sim.height
    canal = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    # Símbolo a la izquierda
    canal.alpha_composite(sim, (0, (alto - sim.height) // 2))
    # Logotipo alineado ópticamente con el centro del símbolo
    x_logo = ancho - tip.width
    y_logo = (alto - tip.height) // 2 + round(alto * 0.02)
    y_logo = max(0, min(alto - tip.height, y_logo))
    canal.alpha_composite(tip, (x_logo, y_logo))

    if con_lema:
        alto_lema = round(ancho * 0.037)
        # El lema original es más estrecho que el lockup: se ensancha para
        # ocupar todo el ancho bajo el símbolo y el logotipo, como en el diseño.
        lema_img = lema.resize((lema_ancho, alto_lema), Image.Resampling.LANCZOS)
        hueco = round(ancho * 0.032)
        total_alto = alto + hueco + alto_lema
        lienzo = Image.new("RGBA", (ancho, total_alto), (0, 0, 0, 0))
        lienzo.alpha_composite(canal, (0, 0))
        x_lema = (ancho - lema_ancho) // 2
        lienzo.alpha_composite(lema_img, (x_lema, alto + hueco))
        canal = lienzo

    return _con_padding(canal)


def recolorear(im: Image.Image, base: tuple[int, int, int]) -> Image.Image:
    """Cambia la parte blanca del logo por `base` y deja el amarillo intacto."""
    px = im.load()
    w, h = im.size
    amax = AMARILLO[0] - AMARILLO[2]  # 183
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            # 0 = blanco/gris (sin amarillo), 1 = amarillo puro
            t = max(0.0, min(1.0, (r - b) / amax))
            px[x, y] = (
                round(base[0] * (1 - t) + AMARILLO[0] * t),
                round(base[1] * (1 - t) + AMARILLO[1] * t),
                round(base[2] * (1 - t) + AMARILLO[2] * t),
                a,
            )
    return im


def crear_favicon(simbolo: Image.Image, destino: Path, tam: int = 512) -> None:
    """Centra el símbolo de la marca en un cuadrado azul redondeado."""
    sim = simbolo.copy()
    sim = sim.crop(sim.getbbox())

    fg = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    lado = round(tam * 0.66)
    ratio = min(lado / sim.width, lado / sim.height)
    sim = sim.resize(
        (round(sim.width * ratio), round(sim.height * ratio)),
        Image.Resampling.LANCZOS,
    )
    fg.paste(sim, ((tam - sim.width) // 2, (tam - sim.height) // 2), sim)

    fondo = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    dibujo = ImageDraw.Draw(fondo)
    dibujo.rounded_rectangle((0, 0, tam - 1, tam - 1), radius=round(tam * 0.22), fill=AZUL)
    fondo.alpha_composite(fg)
    fondo.save(destino, optimize=True)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    logo = Image.open(SRC_LOGO).convert("RGBA")
    simbolo = _recortar_ajustado(logo, (200, 740, 800, 1240))

    # Lockup completo (blanco + amarillo): pie de página y panel del hero.
    completo = _componer_lockup(logo, con_lema=True)
    completo.save(OUT / "logo-oasis-blanco.png", optimize=True)

    # Variantes de color del lockup completo para fondos claros.
    for nombre, color in (
        ("logo-oasis-azul.png", AZUL),
        ("logo-oasis-oscuro.png", OSCURO),
    ):
        recolorear(completo.copy(), color).save(OUT / nombre, optimize=True)

    # Lockup compacto (sin lema): cabecera.
    compacto = _componer_lockup(logo, con_lema=False)
    compacto.save(OUT / "logo-oasis-blanco-compacto.png", optimize=True)
    for nombre, color in (
        ("logo-oasis-azul-compacto.png", AZUL),
        ("logo-oasis-oscuro-compacto.png", OSCURO),
    ):
        recolorear(compacto.copy(), color).save(OUT / nombre, optimize=True)

    crear_favicon(simbolo, OUT / "favicon.png")

    for ruta in sorted(OUT.glob("logo-oasis-*.png")):
        with Image.open(ruta) as gen:
            medidas = f"{gen.width}x{gen.height}"
        print(f"{ruta.name}: {medidas}, {ruta.stat().st_size / 1024:.1f} KB")
    print(f"favicon.png: {(OUT / 'favicon.png').stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
