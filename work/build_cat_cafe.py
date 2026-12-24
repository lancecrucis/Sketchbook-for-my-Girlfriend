"""Build the March 4, 2026 Angels Cat Cafe scrapbook plate."""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
OUT = ROOT / "assets" / "plates" / "angels-cat-cafe-2026.svg"
INK = "#263B59"


def data_uri(path: Path, width: int | None = None, height: int | None = None,
             center: tuple[float, float] = (0.5, 0.5)) -> str:
    suffix = path.suffix.lower()
    if suffix == ".ttf":
        return "data:font/ttf;base64," + b64encode(path.read_bytes()).decode()
    with Image.open(path) as source:
        if suffix == ".png":
            image = source.convert("RGBA")
            if width:
                image.thumbnail((width, height or width), Image.Resampling.LANCZOS)
            fmt, mime = "PNG", "image/png"
        else:
            image = ImageOps.fit(source.convert("RGB"), (width, height),
                                 Image.Resampling.LANCZOS, centering=center)
            fmt, mime = "JPEG", "image/jpeg"
        buf = BytesIO()
        image.save(buf, format=fmt, quality=87, optimize=True)
        return f"data:{mime};base64,{b64encode(buf.getvalue()).decode()}"


def photo(filename: str, x: int, y: int, w: int, h: int, angle: float,
          center: tuple[float, float] = (0.5, 0.5), tape: str = "#d7d2b8") -> str:
    src = data_uri(DOWNLOADS / filename, w * 2, h * 2, center)
    px, py = x + 20, y + 19
    cx, cy = x + (w + 40) / 2, y + (h + 69) / 2
    return f'''<g transform="rotate({angle} {cx} {cy})" filter="url(#paperShadow)">
      <rect x="{x}" y="{y}" width="{w+40}" height="{h+69}" rx="2" fill="#fffaf0"/>
      <image x="{px}" y="{py}" width="{w}" height="{h}" href="{src}"/>
      <rect x="{x+w/2-52}" y="{y-15}" width="104" height="35" rx="1" fill="{tape}" opacity=".69" transform="rotate(-4 {x+w/2} {y})"/>
    </g>'''


def sticker(filename: str, x: int, y: int, w: int, h: int, angle: float) -> str:
    src = data_uri(ROOT / "assets" / "chrome" / filename, w * 2, h * 2)
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{src}" transform="rotate({angle} {x+w/2} {y+h/2})" filter="url(#stickerShadow)"/>'


def build() -> None:
    fonts = ROOT / "assets" / "fonts"
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>
@font-face{{font-family:'La Belle Aurore';src:url({data_uri(fonts / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({data_uri(fonts / 'Caveat.ttf')})}}
</style>
<defs>
  <linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f4ead6"/><stop offset=".55" stop-color="#efe2c8"/><stop offset="1" stop-color="#e9d9bc"/></linearGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".28" numOctaves="3" seed="8" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".07"/></feComponentTransfer></filter>
  <filter id="paperShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="5" dy="9" stdDeviation="8" flood-color="#6b5738" flood-opacity=".25"/></filter>
  <filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="6" stdDeviation="4" flood-color="#5b503e" flood-opacity=".25"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/>
<rect width="1760" height="1240" filter="url(#grain)" opacity=".45"/>
<path d="M77 60 Q90 595 74 1182 M1690 52 Q1670 610 1691 1187" fill="none" stroke="#cbb994" stroke-width="2" opacity=".36"/>
<text x="130" y="164" font-family="La Belle Aurore" font-size="103" fill="{INK}">Angels Cat Cafe</text>
<path d="M134 190 Q458 207 772 188" fill="none" stroke="{INK}" stroke-width="2" opacity=".56"/>
<text x="132" y="233" font-family="Caveat" font-size="40" fill="{INK}">March 4, 2026</text>
<text x="1480" y="146" font-family="Caveat" font-size="35" fill="{INK}" transform="rotate(5 1480 146)">a little cafe day ♡</text>''']

    # Five candid photos in a deliberately uneven, overlapping journal collage.
    parts.extend([
        photo("6170153131744890259.jpg", 145, 291, 545, 710, -3.2, (0.5, 0.50), "#e5c8bc"),
        photo("6170153131744890268.jpg", 713, 257, 378, 428, 3.2, (0.52, 0.53), "#d4d8c3"),
        photo("6170153131744890247.jpg", 661, 730, 411, 351, -2.5, (0.49, 0.47), "#e8d0a6"),
        photo("6170153131744890263.jpg", 1141, 254, 430, 482, -1.5, (0.5, 0.50), "#d5d5bb"),
        photo("6170153131744890251.jpg", 1114, 768, 440, 306, 3.3, (0.5, 0.30), "#ebc2b5"),
    ])
    parts.extend([
        sticker("cat-cafe-orange-sticker.png", 1572, 870, 165, 250, 8),
        sticker("cat-cafe-gray-sticker.png", 45, 979, 243, 166, -9),
        f'''<path d="M177 1134 Q588 1181 1075 1140" fill="none" stroke="{INK}" stroke-width="2" opacity=".27"/>
<text x="862" y="1171" font-family="Caveat" font-size="29" fill="{INK}" opacity=".75">2026</text>
</svg>'''
    ])
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    build()
