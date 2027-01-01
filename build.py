"""Genera index.html: src.html con las fuentes incrustadas, para jugar sin internet."""
import base64
from pathlib import Path

root = Path(__file__).resolve().parent
css = ''.join(
    '@font-face{font-family:Grandstander;font-weight:%s;src:url(data:font/woff2;base64,%s) format("woff2")}\n'
    % (w, base64.b64encode((root / f'fonts/grandstander-latin-{w}-normal.woff2').read_bytes()).decode())
    for w in (500, 800))
html = (root / 'src.html').read_text(encoding='utf-8').replace('/*FONTS*/', css)
(root / 'index.html').write_text(html, encoding='utf-8')
