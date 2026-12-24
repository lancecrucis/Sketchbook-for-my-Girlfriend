"""Build the two December 8, 2025 Tinatangi Café scrapbook pages."""

from build_bookchigo import ROOT, photo, sticker, uri


INK = "#263B59"
FONTS = ROOT / "assets" / "fonts"


def opening(subtitle: str) -> list[str]:
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>@font-face{{font-family:'La Belle Aurore';src:url({uri(FONTS / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({uri(FONTS / 'Caveat.ttf')})}}</style>
<defs>
<linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f2eadb"/><stop offset=".56" stop-color="#e9e6d7"/><stop offset="1" stop-color="#e1e3d2"/></linearGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".29" numOctaves="3" seed="11" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".065"/></feComponentTransfer></filter>
<filter id="photoShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="4" dy="8" stdDeviation="7" flood-color="#4e5445" flood-opacity=".24"/></filter>
<filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#4b4d40" flood-opacity=".24"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/><rect width="1760" height="1240" filter="url(#grain)" opacity=".4"/>
<path d="M72 52 Q83 614 71 1184 M1691 54 Q1674 600 1692 1185" fill="none" stroke="#b4b7a2" stroke-width="2" opacity=".38"/>
<text x="128" y="151" font-family="La Belle Aurore" font-size="87" fill="{INK}">Tinatangi Café</text>
<path d="M132 184 Q455 199 810 182" stroke="{INK}" stroke-width="2" opacity=".55" fill="none"/>
<text x="132" y="230" font-family="Caveat" font-size="41" fill="{INK}">December 8, 2025</text>
<text x="1120" y="159" font-family="Caveat" font-size="37" fill="{INK}" transform="rotate(3 1120 159)">{subtitle}</text>''']


def make_page(number: int, subtitle: str, photos: list[str], stickers: list[str]) -> None:
    content = opening(subtitle)
    content.extend(photos)
    content.extend(stickers)
    content.append(f'<text x="863" y="1207" font-family="Caveat" font-size="28" fill="{INK}" opacity=".78">2025</text></svg>')
    path = ROOT / "assets" / "plates" / f"tinatangi-cafe-2025-{number}.svg"
    path.write_text("\n".join(content), encoding="utf-8")
    print(path)


make_page(1, "coffee and us", [
    photo("6174869250649034087.jpg", 105, 292, 590, 462, -2.0, (0.5, 0.5), tape="#c8d0ad"),
    photo("6174869250649034070.jpg", 750, 285, 346, 478, 1.7, (0.5, 0.5), tape="#d1bfaa"),
    photo("6174869250649034073.jpg", 1155, 292, 453, 462, -1.8, (0.5, 0.5), tape="#c5cdb5"),
    photo("6174869250649034085.jpg", 124, 870, 225, 238, -1.5, (0.5, 0.5), small=True),
    photo("6174869250649034071.jpg", 444, 870, 225, 238, 1.4, (0.5, 0.5), small=True),
    photo("6174869250649034067.jpg", 764, 870, 225, 238, -1.2, (0.5, 0.5), small=True),
    photo("6174869250649034125.jpg", 1084, 870, 225, 238, 1.6, (0.5, 0.5), small=True),
    photo("6174869250649034096.jpg", 1404, 870, 225, 238, -1.4, (0.5, 0.5), small=True),
], [sticker("tinatangi-coffee-cup.png", 1480, 39, 176, 185, 8)])

make_page(2, "among the trees", [
    photo("6174869250649034136.jpg", 126, 287, 430, 478, -2.0, (0.5, 0.82), tape="#c6d0b5"),
    photo("6174869250649034095.jpg", 662, 278, 430, 489, 1.7, (0.5, 0.84), tape="#d5c7ad"),
    photo("6174869250649034094.jpg", 1194, 287, 430, 478, -1.8, (0.5, 0.85), tape="#c1cdb7"),
    photo("6174869250649034139.jpg", 131, 869, 295, 239, -1.5, (0.5, 0.55), small=True),
    photo("6174869250649034133.jpg", 522, 869, 295, 239, 1.4, (0.5, 0.55), small=True),
    photo("6174869250649034132.jpg", 913, 869, 295, 239, -1.2, (0.5, 0.55), small=True),
    photo("6174869250649034092.jpg", 1304, 869, 295, 239, 1.6, (0.5, 0.55), small=True),
], [
    sticker("tinatangi-coffee-beans.png", 1370, 62, 136, 137, -10),
    sticker("tinatangi-leafy-lights.png", 1510, 48, 178, 168, 8),
])
