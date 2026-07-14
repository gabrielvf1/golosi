#!/usr/bin/env python3
"""Monta o index.html final: concatena src/*.html e embute assets/*.webp em base64.

Uso: python3 build.py
Os placeholders {{TUBE}}, {{POUCH193}}, {{POUCH304}}, {{BISCUITS}}, {{MACRO}}
nos arquivos de src/ são substituídos por data URIs.
"""
import base64, glob, os

def b64(path: str) -> str:
    with open(path, 'rb') as fh:
        return 'data:image/webp;base64,' + base64.b64encode(fh.read()).decode()

PLACEHOLDERS = {
    '{{TUBE}}': 'assets/tube.webp',
    '{{POUCH193}}': 'assets/pouch193.webp',
    '{{POUCH304}}': 'assets/pouch304.webp',
    '{{BISCUITS}}': 'assets/cookie_cut.webp',
    '{{MACRO}}': 'assets/cookie_photo.webp',
}

def main():
    html = ''.join(open(p).read() for p in sorted(glob.glob('src/*.html')))
    for key, path in PLACEHOLDERS.items():
        assert key in html, f'placeholder ausente no src: {key}'
        html = html.replace(key, b64(path))
    assert '{{' not in html, 'placeholder não resolvido!'
    with open('index.html', 'w') as f:
        f.write(html)
    print(f'index.html gerado: {os.path.getsize("index.html")//1024} KB')

if __name__ == '__main__':
    main()
