"""Bundle a portable WebGL 2 studio. Uses the Python standard library only."""
from pathlib import Path
from argparse import ArgumentParser
import base64

def main():
    args = ArgumentParser(description=__doc__)
    args.add_argument('destination', type=Path)
    dst = args.parse_args().destination
    if dst.suffix.lower() != '.html':
        args.error('Choose a new .html file')
    assets = Path(__file__).resolve().parent.parent / 'assets'
    html = (assets / 'studio.html').read_text(encoding='utf-8')
    font = (assets / 'outfit.woff2').read_bytes()
    license_text = (assets / 'outfit-OFL.txt').read_text(encoding='utf-8')
    player = (assets / 'player.js').read_text(encoding='utf-8')
    html = html.replace('/*PLAYER*/', player).replace('FONT_DATA', base64.b64encode(font).decode('ascii'))
    html += '\n<!-- Outfit font license\n' + license_text.replace('--','- -') + '\n-->\n'
    with dst.open('x', encoding='utf-8') as f:
        f.write(html)

if __name__ == '__main__':
    main()
