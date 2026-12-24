"""Build the May 19, 2026 U-Games scrapbook page."""

from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

from build_bookchigo import ROOT, sticker, uri


DOWNLOADS = Path.home() / "Downloads"
OUT = ROOT / "assets" / "plates" / "u-games-2026.svg"
INK = "#263B59"


def photo(name: str, x: int, y: int, w: int, h: int, angle: float,
          small: bool = False, upright: bool = False,
          center: tuple[float, float] = (0.5, 0.5)) -> str:
    with Image.open(DOWNLOADS / name) as source:
        image = source.convert("RGB")
        if upright:
            image = image.rotate(-90, expand=True)
        image = ImageOps.fit(image, (w * 2, h * 2), Image.Resampling.LANCZOS,
                             centering=center)
        buf = BytesIO()
        image.save(buf, format="JPEG", quality=87, optimize=True)
    src = "data:image/jpeg;base64," + b64encode(buf.getvalue()).decode()
    pad, bottom = (11, 21) if small else (18, 40)
    cx, cy = x + w / 2 + pad, y + h / 2 + pad
    tape_w, tape_h = (67, 22) if small else (96, 32)
    return f'''<g transform="rotate({angle} {cx} {cy})" filter="url(#photoShadow)">
      <rect x="{x}" y="{y}" width="{w+2*pad}" height="{h+pad+bottom}" rx="2" fill="#fffaf4"/>
      <image x="{x+pad}" y="{y+pad}" width="{w}" height="{h}" href="{src}"/>
      <rect x="{cx-tape_w/2}" y="{y-tape_h/2}" width="{tape_w}" height="{tape_h}" fill="#b9a1cf" opacity=".67" transform="rotate(-4 {cx} {y})"/>
    </g>'''


fonts = ROOT / "assets" / "fonts"
parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>@font-face{{font-family:'La Belle Aurore';src:url({uri(fonts / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({uri(fonts / 'Caveat.ttf')})}}</style>
<defs>
<linearGradient id="paper" x2="1" y2="1"><stop stop-color="#efe8e9"/><stop offset=".55" stop-color="#e9dfe9"/><stop offset="1" stop-color="#e2d4e6"/></linearGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".29" numOctaves="3" seed="12" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".06"/></feComponentTransfer></filter>
<filter id="photoShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="4" dy="8" stdDeviation="7" flood-color="#4a3158" flood-opacity=".25"/></filter>
<filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#463251" flood-opacity=".23"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/><rect width="1760" height="1240" filter="url(#grain)" opacity=".4"/>
<path d="M73 53 Q85 610 74 1181 M1687 55 Q1673 600 1691 1183" fill="none" stroke="#bca8c5" stroke-width="2" opacity=".42"/>
<text x="134" y="163" font-family="La Belle Aurore" font-size="108" fill="{INK}">U-Games</text>
<path d="M136 190 Q350 203 579 189" fill="none" stroke="{INK}" stroke-width="2" opacity=".56"/>
<text x="136" y="236" font-family="Caveat" font-size="41" fill="{INK}">May 19, 2026</text>
<text x="1320" y="146" font-family="Caveat" font-size="34" fill="{INK}" transform="rotate(4 1320 146)">game day</text>''']

parts.extend([
    photo("6080196815551664729.jpg", 127, 278, 480, 496, -2.2),
    photo("6080196815551664744.jpg", 667, 274, 402, 504, 2.1),
    photo("6080196815551664737.jpg", 1120, 282, 419, 493, -1.8),
    photo("6080196815551664761.jpg", 128, 868, 207, 245, -1.8, small=True, center=(0.5, 0.5)),
    photo("6080196815551664754.jpg", 380, 868, 207, 245, 1.4, small=True),
    photo("6080196815551664752.jpg", 632, 868, 207, 245, -1.4, small=True, upright=True),
    photo("6080196815551664742.jpg", 884, 868, 207, 245, 1.6, small=True),
    photo("6080196815551664735.jpg", 1136, 868, 207, 245, -1.6, small=True),
    photo("6080196815551664734.jpg", 1388, 868, 207, 245, 1.7, small=True),
    sticker("u-games-basketball.png", 41, 1073, 155, 145, -8),
    sticker("u-games-megaphone.png", 1517, 1082, 216, 139, 6),
    sticker("u-games-pennant.png", 1485, 35, 147, 177, 9),
    f'<text x="863" y="1205" font-family="Caveat" font-size="28" fill="{INK}" opacity=".76">2026</text></svg>',
])
OUT.write_text("\n".join(parts), encoding="utf-8")
