#!/usr/bin/env python3
"""Prepara los assets de marca de Oasis a partir de los originales en visual/.

- Recorta el aire transparente del logo y deja un margen pequeño.
- Genera variantes de color del logo (blanco, azul y oscuro) manteniendo
  el amarillo original en los acentos.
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
OSCURO = (23, 23, 23)     # #171717
# El amarillo real del logo (255, 210, 72) = #FFD248. Se conserva tal cual.
AMARILLO = (255, 210, 72)

PADDING = 32


def recortar_logo(im: Image.Image) -> Image.Image:
    bbox = im.getbbox()
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    out = Image.new("RGBA", (w + 2 * PADDING, h + 2 * PADDING), (0, 0, 0, 0))
    out.paste(im.crop(bbox), (PADDING, PADDING))
    return out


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


def crear_favicon(logo: Image.Image, destino: Path, tam: int = 512) -> None:
    """Toma el símbolo (parte izquierda) y lo centra en un cuadrado azul."""
    alpha = logo.getchannel("A")
    w, h = logo.size
    # Proyección por columnas para separar el símbolo del texto
    columnas = [any(alpha.getpixel((x, y)) > 40 for y in range(h)) for x in range(w)]
    fin_simbolo = w
    visto = False
    for x, ocupada in enumerate(columnas):
        if ocupada:
            visto = True
            fin_simbolo = x
        elif visto:
            # primer hueco ancho tras el símbolo
            if x + 24 < w and not any(columnas[x:x + 24]):
                break
    simbolo = logo.crop((0, 0, fin_simbolo + 1, h))
    simbolo = simbolo.crop(simbolo.getbbox())

    fg = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    lado = round(tam * 0.78)
    ratio = min(lado / simbolo.width, lado / simbolo.height)
    sim = simbolo.resize(
        (round(simbolo.width * ratio), round(simbolo.height * ratio)),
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

    logo_blanco = recortar_logo(logo)

    # Variante para fondos azules/oscuros: logo original (blanco + amarillo)
    logo_blanco.save(OUT / "logo-oasis-blanco.png", optimize=True)

    # Variantes para fondos claros
    base = logo_blanco.copy()
    recolorear(base, AZUL).save(OUT / "logo-oasis-azul.png", optimize=True)

    base = logo_blanco.copy()
    recolorear(base, OSCURO).save(OUT / "logo-oasis-oscuro.png", optimize=True)

    crear_favicon(logo_blanco, OUT / "favicon.png")

    for nombre in ("logo-oasis-blanco.png", "logo-oasis-azul.png", "logo-oasis-oscuro.png", "favicon.png"):
        ruta = OUT / nombre
        print(f"{nombre}: {ruta.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
