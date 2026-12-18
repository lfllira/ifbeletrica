"""Logo Prancheta (conceito A2): prancheta verde cuja folha é um painel solar.
Gera ícone e assinatura horizontal em SVG (texto convertido em curvas) e PNG."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg, os

FS = '/home/claude/v114/node_modules/@fontsource/'
GREEN, INK, RED, WHITE, MUTED = '#2F9E41', '#1C2B21', '#CD191E', '#FFFFFF', '#5E6862'

def text_path(font_file, text, size, x, y, spacing=0.0):
    f = TTFont(font_file); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    s = size / upm; out = []; cx = x
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None: continue
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d = pen.getCommands()
        if d: out.append(d)
        cx += gs[g].width * s + spacing
    return ' '.join(out), cx - spacing - x

def icon(x=0, y=0, k=1.0, clip_stroke=True):
    """Ícone em caixa 64×64: prancheta verde; a folha é um painel solar (células em
    retrato, levemente inclinadas) com uma célula vermelha."""
    px, py, pw, ph = 13, 18, 38, 38
    cols, rows, m, gap = 4, 3, 3.2, 1.6
    cw, ch = (pw - 2*m - (cols-1)*gap) / cols, (ph - 2*m - (rows-1)*gap) / rows
    cells = []
    for r in range(rows):
        for c in range(cols):
            fill = RED if (r, c) == (0, 3) else WHITE
            cells.append(f'<rect x="{px+m+c*(cw+gap):.2f}" y="{py+m+r*(ch+gap):.2f}" width="{cw:.2f}" height="{ch:.2f}" rx="0.5" fill="{fill}"/>')
    cx, cy = px + pw/2, py + ph/2
    panel = (f'<g transform="translate({cx} {cy}) skewX(-9) translate({-cx} {-cy})">'
             f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="2" fill="{INK}"/>' + ''.join(cells) + '</g>')
    clip = f'<rect x="21" y="3" width="22" height="12" rx="3.5" fill="{INK}"/><rect x="28" y="6.5" width="8" height="3" rx="1.5" fill="{GREEN}"/>'
    return (f'<g transform="translate({x} {y}) scale({k})">'
            f'<rect x="5" y="9" width="54" height="53" rx="9" fill="{GREEN}"/>' + panel + clip + '</g>')

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')

os.makedirs('out', exist_ok=True)
files = {}
files['prancheta-icone.svg'] = svg(64, 64, icon(), 'Prancheta')

def lockup(dark=False):
    word, ww = text_path(FS+'archivo-narrow/files/archivo-narrow-latin-700-normal.woff2', 'PRANCHETA', 44, 84, 47, 2.2)
    sub, sw = text_path(FS+'geist-sans/files/geist-sans-latin-500-normal.woff2', 'IFB · cursos de energia', 15.5, 85, 70)
    W = int(84 + max(ww, sw) + 6)
    tc, sc = (WHITE, '#C9D3CC') if dark else (INK, MUTED)
    body = icon(0, 6) + f'<path d="{word}" fill="{tc}"/><path d="{sub}" fill="{sc}"/>'
    return W, body
W, b = lockup(); files['prancheta-horizontal.svg'] = svg(W, 76, b, 'Prancheta · IFB · cursos de energia')
W2, b2 = lockup(True); files['prancheta-horizontal-fundo-escuro.svg'] = svg(W2, 76, b2, 'Prancheta · IFB · cursos de energia')

for n, s in files.items():
    open('out/' + n, 'w').write(s)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/prancheta-icone-512.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/prancheta-icone-192.png', output_width=192, output_height=192)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/favicon-32.png', output_width=32, output_height=32)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/apple-touch-icon.png', output_width=180, output_height=180, background_color='white')
cairosvg.svg2png(bytestring=files['prancheta-horizontal.svg'].encode(), write_to='out/prancheta-horizontal.png', output_width=W*4)
print('ok', W, sorted(os.listdir('out')))
