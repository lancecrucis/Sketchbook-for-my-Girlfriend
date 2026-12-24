"""Build the three June 3, 2026 People's Park scrapbook pages."""

from build_bookchigo import ROOT, photo, sticker, uri


INK = "#263B59"
FONTS = ROOT / "assets" / "fonts"


def opening(subtitle: str) -> list[str]:
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>@font-face{{font-family:'La Belle Aurore';src:url({uri(FONTS / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({uri(FONTS / 'Caveat.ttf')})}}</style>
<defs>
<linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f5eadb"/><stop offset=".56" stop-color="#e9e9db"/><stop offset="1" stop-color="#e6e2d7"/></linearGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".29" numOctaves="3" seed="12" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".065"/></feComponentTransfer></filter>
<filter id="photoShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="4" dy="8" stdDeviation="7" flood-color="#4e584d" flood-opacity=".24"/></filter>
<filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#4d5145" flood-opacity=".24"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/><rect width="1760" height="1240" filter="url(#grain)" opacity=".4"/>
<path d="M72 52 Q83 614 71 1184 M1691 54 Q1674 600 1692 1185" fill="none" stroke="#aebbab" stroke-width="2" opacity=".38"/>
<text x="128" y="158" font-family="La Belle Aurore" font-size="102" fill="{INK}">People's Park</text>
<path d="M132 184 Q425 199 742 182" stroke="{INK}" stroke-width="2" opacity=".55" fill="none"/>
<text x="132" y="230" font-family="Caveat" font-size="41" fill="{INK}">June 3, 2026</text>
<text x="1100" y="159" font-family="Caveat" font-size="38" fill="{INK}" transform="rotate(3 1100 159)">{subtitle}</text>''']


def make_page(number: int, subtitle: str, photos: list[str], sticker_html: str) -> None:
    content = opening(subtitle)
    content.extend(photos)
    content.append(sticker_html)
    content.append(f'<text x="863" y="1207" font-family="Caveat" font-size="28" fill="{INK}" opacity=".78">2026</text></svg>')
    path = ROOT / "assets" / "plates" / f"peoples-park-2026-{number}.svg"
    path.write_text("\n".join(content), encoding="utf-8")
    print(path)


make_page(1, "the walk", [
    photo("6125358448208711876.jpg", 126, 287, 430, 478, -2.0, (0.5, 0.50), tape="#c6d1b5"),
    photo("6125358448208711893.jpg", 662, 278, 430, 489, 1.7, (0.5, 0.50), tape="#d5c6ab"),
    photo("6125358448208711855.jpg", 1194, 287, 430, 478, -1.8, (0.5, 0.51), tape="#c1cdbb"),
    photo("6125358448208711851.jpg", 129, 867, 206, 241, -1.5, (0.5, 0.5), small=True),
    photo("6125358448208711909.jpg", 381, 867, 206, 241, 1.4, (0.5, 0.5), small=True),
    photo("6125358448208712026.jpg", 633, 867, 206, 241, -1.2, (0.5, 0.5), small=True),
    photo("6125358448208712027 (1).jpg", 885, 867, 206, 241, 1.6, (0.5, 0.5), small=True),
    photo("6125358448208712028.jpg", 1137, 867, 206, 241, -1.4, (0.5, 0.5), small=True),
    photo("6125358448208712042.jpg", 1389, 867, 206, 241, 1.5, (0.5, 0.5), small=True),
], sticker("peoples-park-shoes.png", 1503, 40, 185, 185, 9))

make_page(2, "golden hour", [
    photo("6125358448208711981.jpg", 126, 287, 430, 478, -2.0, (0.15, 0.5), tape="#d7c7a3"),
    photo("6125358448208712007.jpg", 662, 278, 430, 489, 1.7, (0.5, 0.50), tape="#d9bda8"),
    photo("6125358448208711970.jpg", 1194, 287, 430, 478, -1.8, (0.5, 0.52), tape="#cad0ba"),
    photo("6125358448208712013.jpg", 129, 867, 206, 241, -1.5, (0.5, 0.5), small=True),
    photo("6125358448208711999.jpg", 381, 867, 206, 241, 1.4, (0.5, 0.5), small=True),
    photo("6125358448208711990.jpg", 633, 867, 206, 241, -1.2, (0.5, 0.5), small=True),
    photo("6125358448208711967.jpg", 885, 867, 206, 241, 1.6, (0.5, 0.5), small=True),
    photo("6125358448208711958.jpg", 1137, 867, 206, 241, -1.4, (0.5, 0.5), small=True),
    photo("6125358448208711957.jpg", 1389, 867, 206, 241, 1.5, (0.5, 0.5), small=True),
], sticker("peoples-park-sun.png", 1505, 41, 184, 184, 8))

make_page(3, "together", [
    photo("6125358448208711950.jpg", 126, 287, 430, 478, -2.0, (0.2, 0.5), tape="#d9c7ac"),
    photo("6125358448208712032.jpg", 662, 278, 430, 489, 1.7, (0.5, 0.50), tape="#c9cbb7"),
    photo("6125358448208712030.jpg", 1194, 287, 430, 478, -1.8, (0.5, 0.51), tape="#c3d0b8"),
    photo("6125358448208711952.jpg", 104, 867, 181, 241, -1.5, (0.5, 0.5), small=True),
    photo("6125358448208711935.jpg", 342, 867, 181, 241, 1.4, (0.5, 0.5), small=True),
    photo("6125358448208712037.jpg", 580, 867, 181, 241, -1.2, (0.5, 0.5), small=True),
    photo("6125358448208712033.jpg", 818, 867, 181, 241, 1.6, (0.5, 0.5), small=True),
    photo("6125358448208712034.jpg", 1056, 867, 181, 241, -1.4, (0.5, 0.5), small=True),
    photo("6125358448208712040.jpg", 1294, 867, 181, 241, 1.5, (0.5, 0.5), small=True),
    photo("6125358448208712036.jpg", 1532, 867, 181, 241, -1.5, (0.5, 0.5), small=True),
], sticker("peoples-park-pine.png", 1473, 55, 219, 149, -10))
