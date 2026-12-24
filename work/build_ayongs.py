"""Build two April 24, 2026 Ayong's Adventure Park pages."""

from pathlib import Path

from build_bookchigo import ROOT, photo, sticker, uri


INK = "#263B59"
FONTS = ROOT / "assets" / "fonts"


def opening(subtitle: str) -> list[str]:
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1760" height="1240" viewBox="0 0 1760 1240">
<style>@font-face{{font-family:'La Belle Aurore';src:url({uri(FONTS / 'LaBelleAurore.ttf')})}}
@font-face{{font-family:'Caveat';src:url({uri(FONTS / 'Caveat.ttf')})}}</style>
<defs>
<linearGradient id="paper" x2="1" y2="1"><stop stop-color="#f2ead8"/><stop offset=".55" stop-color="#e6e5d5"/><stop offset="1" stop-color="#e1ded1"/></linearGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".29" numOctaves="3" seed="9" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".065"/></feComponentTransfer></filter>
<filter id="photoShadow" x="-15%" y="-15%" width="130%" height="135%"><feDropShadow dx="4" dy="8" stdDeviation="7" flood-color="#394e57" flood-opacity=".24"/></filter>
<filter id="stickerShadow" x="-25%" y="-25%" width="150%" height="150%"><feDropShadow dx="3" dy="5" stdDeviation="4" flood-color="#374b50" flood-opacity=".25"/></filter>
</defs>
<rect width="1760" height="1240" fill="url(#paper)"/><rect width="1760" height="1240" filter="url(#grain)" opacity=".4"/>
<path d="M72 52 Q83 614 71 1184 M1691 54 Q1674 600 1692 1185" fill="none" stroke="#b4b8a7" stroke-width="2" opacity=".36"/>
<text x="128" y="158" font-family="La Belle Aurore" font-size="94" fill="{INK}">Ayong's Adventure Park</text>
<path d="M132 183 Q541 199 991 181" stroke="{INK}" stroke-width="2" opacity=".55" fill="none"/>
<text x="132" y="229" font-family="Caveat" font-size="40" fill="{INK}">April 24, 2026</text>
<text x="1435" y="153" font-family="Caveat" font-size="33" fill="{INK}" transform="rotate(4 1435 153)">{subtitle}</text>''']


def make_page(filename: str, photos: list[str], sticker_html: str) -> None:
    content = opening("the adventure" if filename.endswith("1.svg") else "the water")
    content.extend(photos)
    content.append(sticker_html)
    content.append(f'<text x="861" y="1207" font-family="Caveat" font-size="28" fill="{INK}" opacity=".78">2026</text></svg>')
    (ROOT / "assets" / "plates" / filename).write_text("\n".join(content), encoding="utf-8")


make_page("ayongs-adventure-2026-1.svg", [
    photo("6296470890174156448.jpg", 123, 278, 492, 493, -2.5, (0.5, 0.46), tape="#c3d4d0"),
    photo("6296470890174156457.jpg", 669, 275, 400, 505, 2.2, (0.5, 0.52), tape="#e2cab3"),
    photo("6296470890174156425.jpg", 1122, 273, 421, 514, -1.8, (0.5, 0.53), tape="#bfcfd0"),
    photo("6296470890174156485.jpg", 129, 871, 335, 230, -2, (0.5, 0.40), small=True),
    photo("6296470890174156486.jpg", 508, 872, 335, 230, 1.5, (0.5, 0.40), small=True),
    photo("6296470890174156470.jpg", 887, 871, 335, 230, -1.4, (0.5, 0.42), small=True),
    photo("6296470890174156439.jpg", 1266, 872, 335, 230, 1.7, (0.5, 0.50), small=True),
], sticker("ayongs-swim-ring.png", 37, 1041, 182, 159, -8))

make_page("ayongs-adventure-2026-2.svg", [
    photo("6296470890174156594.jpg", 120, 273, 518, 488, -2, (0.50, 0.52), tape="#bad0cb"),
    photo("6296470890174156585.jpg", 689, 271, 397, 498, 2.1, (0.5, 0.50), tape="#d9c9b0"),
    photo("6296470890174156538.jpg", 1136, 276, 402, 495, -2.3, (0.5, 0.50), tape="#b9cdd1"),
    photo("6296470890174156592 (1).jpg", 129, 865, 206, 245, -1.8, (0.5, 0.48), small=True),
    photo("6296470890174156569.jpg", 381, 865, 206, 245, 1.5, (0.5, 0.50), small=True),
    photo("6296470890174156526.jpg", 633, 865, 206, 245, -1.4, (0.5, 0.50), small=True),
    photo("6296470890174156508.jpg", 885, 865, 206, 245, 1.8, (0.5, 0.44), small=True),
    photo("6296470890174156500.jpg", 1137, 865, 206, 245, -1.5, (0.5, 0.45), small=True),
    photo("6296470890174156494.jpg", 1389, 865, 206, 245, 1.5, (0.5, 0.43), small=True),
], sticker("ayongs-swim-goggles.png", 1491, 1081, 235, 126, 7))
