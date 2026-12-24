"""Build the April 22, 2026 Bookchigo scrapbook plate."""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
OUT = ROOT / "assets" / "plates" / "bookchigo-2026.svg"
INK = "#263B59"


def uri(path: Path, width: int | None = None, height: int | None = None,
        center: tuple[float, float] = (0.5, 0.5)) -> str:
    if path.suffix.lower() == ".ttf":
        return "data:font/ttf;base64," + b64encode(path.read_bytes()).decode()
    with Image.open(path) as source:
        if path.suffix.lower() == ".png":
            image = source.convert("RGBA")
            image.thumbnail((width, height), Image.Resampling.LANCZOS)
            fmt, mime = "PNG", "image/png"
        else:
            image = ImageOps.fit(source.convert("RGB"), (width, height),
                                 Image.Resampling.LANCZOS, centering=center)
            fmt, mime = "JPEG", "image/jpeg"
        buf = BytesIO()
        image.save(buf, format=fmt, quality=87, optimize=True)
        return f"data:{mime};base64,{b64encode(buf.getvalue()).decode()}"


def photo(filename: str, x: int, y: int, w: int, h: int, angle: float,
          center: tuple[float, float] = (0.5, 0.5), small: bool = False,
          tape: str = "#d8c7a8") -> str:
    pad = 11 if small else 18
    bottom = 21 if small else 42
    tape_w = 67 if small else 95
    tape_h = 22 if small else 32
    src = uri(DOWNLOADS / filename, w * 2, h * 2, center)
    cx, cy = x + w / 2 + pad, y + h / 2 + pad
    return f'''<g transform="rotate({angle} {cx} {cy})" filter="url(#photoShadow)">
      <rect x="{x}" y="{y}" width="{w+pad*2}" height="{h+pad+bottom}" rx="2" fill="#fffaf0"/>
      <image x="{x+pad}" y="{y+pad}" width="{w}" height="{h}" href="{src}"/>
      <rect x="{cx-tape_w/2}" y="{y-tape_h/2}" width="{tape_w}" height="{tape_h}" fill="{tape}" opacity=".68" transform="rotate(-3 {cx} {y})"/>
    </g>'''


def sticker(filename: str, x: int, y: int, w: int, h: int, angle: float) -> str:
    src = uri(ROOT / "assets" / "chrome" / filename, w * 2, h * 2)
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="{src}" transform="rotate({angle} {x+w/2} {y+h/2})" filter="url(#stickerShadow)"/>'


def build() -> None:
    fonts = ROOT / "assets" / "fonts"
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>
@font-face{{font-family:'La Belle Aurore';src:url({uri(fonts / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({uri(fonts / 'Caveat.ttf')})}}
</style>
<defs>
  <linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f3e6cc"/><stop offset=".58" stop-color="#ecddbf"/><stop offset="1" stop-color="#e6d3ac"/></linearGradient>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".3" numOctaves="3" seed="4" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".065"/></feComponentTransfer></filter>
  <filter id="photoShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="4" dy="7" stdDeviation="7" flood-color="#584027" flood-opacity=".28"/></filter>
  <filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#53422c" flood-opacity=".24"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/>
<rect width="1760" height="1240" filter="url(#grain)" opacity=".42"/>
<path d="M73 55 Q90 610 73 1182 M1684 55 Q1672 608 1687 1182" fill="none" stroke="#c5ac83" stroke-width="2" opacity=".35"/>
<text x="132" y="169" font-family="La Belle Aurore" font-size="112" fill="{INK}">Bookchigo</text>
<path d="M135 191 Q357 204 583 190" fill="none" stroke="{INK}" stroke-width="2" opacity=".58"/>
<text x="136" y="236" font-family="Caveat" font-size="42" fill="{INK}">April 22, 2026</text>
<text x="1366" y="155" font-family="Caveat" font-size="34" fill="{INK}" transform="rotate(4 1366 155)">among the books</text>''']

    # Three larger photographs establish the bookstore; all six additional
    # portraits are kept together as a small contact-sheet-like strip below.
    parts.extend([
        photo("6289567151152633265.jpg", 129, 304, 485, 443, -2.4, (0.54, 0.5), tape="#d0bc99"),
        photo("6289567151152633290.jpg", 678, 267, 390, 486, 2.0, (0.5, 0.49), tape="#dbc2a4"),
        photo("6289567151152633211.jpg", 1129, 295, 397, 468, -2.2, (0.52, 0.5), tape="#c5c8ac"),
    ])
    smaller = [
        ("6289567151152633270.jpg", 133, -2.4),
        ("6289567151152633249.jpg", 386, 1.8),
        ("6289567151152633266.jpg", 639, -1.2),
        ("6289567151152633260 (2).jpg", 892, 2.0),
        ("6289567151152633257.jpg", 1145, -2.0),
        ("6289567151152633291.jpg", 1398, 1.6),
    ]
    for filename, x, angle in smaller:
        parts.append(photo(filename, x, 874, 204, 244, angle,
                           (0.5, 0.37), small=True, tape="#d8c4a5"))
    parts.extend([
        sticker("bookchigo-stack-sticker.png", 33, 1074, 193, 128, -8),
        sticker("bookchigo-open-book-sticker.png", 1505, 1089, 235, 135, 6),
        f'''<text x="863" y="1207" font-family="Caveat" font-size="28" fill="{INK}" opacity=".78">2026</text>
</svg>'''
    ])
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    build()
