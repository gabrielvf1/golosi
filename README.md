# Nutella® Biscuits — Landing Page

Landing page de produto único, focada em conversão. Single-file HTML com GSAP
(ScrollTrigger) + Three.js, imagens WebP embutidas em base64.

## Estrutura

```
index.html   → build final, pronto para deploy (auto-contido)
src/         → fontes numerados (CSS, markup, scripts) concatenados na ordem
assets/      → imagens WebP originais (recortes com fundo removido)
build.py     → gera o index.html a partir de src/ + assets/
netlify.toml → config de deploy
```

## Editar e rebuildar

1. Edite os arquivos em `src/` (nunca o `index.html` direto — ele é gerado).
2. Rode `python3 build.py`.
3. O `index.html` novo já está pronto para deploy.

Imagens novas: salve em `assets/` como WebP, adicione o placeholder em
`PLACEHOLDERS` no `build.py` e use `{{NOME}}` no src.

## Deploy (Netlify)

```bash
netlify login              # autenticação via browser (não use tokens em texto)
netlify deploy --prod --dir=.
```

## Convenções

- Paleta em CSS custom properties no `:root` (src/01)
- Animações respeitam `prefers-reduced-motion`
- Three.js desliga em telas < 560px
- Preços/formatos: objeto `FORMATS` no src/05
