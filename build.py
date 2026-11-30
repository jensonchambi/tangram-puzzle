#!/usr/bin/env python3
"""Build the offline, self-contained index.html; standard library only."""
from pathlib import Path
root=Path(__file__).resolve().parent
html=(root/'index.template.html').read_text(encoding='utf-8')
css=(root/'css/styles.css').read_text(encoding='utf-8')
js='\n'.join([(root/'js/geometry.js').read_text(encoding='utf-8'),(root/'data/figures.js').read_text(encoding='utf-8').replace('export const FIGURES','const FIGURES'),(root/'js/app.js').read_text(encoding='utf-8')])
assert '</script' not in js.lower()
(root/'index.html').write_text(html.replace('/*__CSS__*/',css).replace('/*__JS__*/',js),encoding='utf-8')
print('index.html generated')
