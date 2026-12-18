"""Logo IFB Elétrica: sol, painel solar e plugue (substitui a prancheta A2 em 17/12/2026).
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

def icon(x=0, y=0, k=1.0, dark=False):
    """Ícone em caixa 64×64: sol vermelho, painel solar verde inclinado (3×3) e cabo com plugue."""
    import math
    st = WHITE if dark else GREEN
    p = []
    cx, cy, r = 17, 15, 7.2
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED}"/>')
    for a in (180, 225, 270, 315, 135):
        t = math.radians(a)
        p.append(f'<line x1="{cx+math.cos(t)*(r+3):.2f}" y1="{cy+math.sin(t)*(r+3):.2f}" x2="{cx+math.cos(t)*(r+7):.2f}" y2="{cy+math.sin(t)*(r+7):.2f}" stroke="{st}" stroke-width="2.6" stroke-linecap="round"/>')
    ox, oy, w, h, sk, gap = 24, 22, 32, 24, -10, 1.8
    cw, ch = (w-2*gap)/3, (h-2*gap)/3
    P = lambda u, v: (ox+u+sk*v/h, oy+v)
    for i in range(3):
        for j in range(3):
            u0, v0 = j*(cw+gap), i*(ch+gap)
            pts = [P(u0, v0), P(u0+cw, v0), P(u0+cw, v0+ch), P(u0, v0+ch)]
            p.append('<polygon points="' + ' '.join(f'{X:.2f},{Y:.2f}' for X, Y in pts) + f'" fill="{GREEN}" stroke="{GREEN}" stroke-width="0.8" stroke-linejoin="round"/>')
    bx, by = P(w/2, h)
    p.append(f'<path d="M{bx:.2f} {by+1:.2f} V50.5" stroke="{GREEN}" stroke-width="3.2" stroke-linecap="round"/>')
    p.append(f'<path d="M{bx:.2f} 50 C{bx:.2f} 56.5 {bx+4:.2f} 57 {bx+9:.2f} 57 H44" fill="none" stroke="{st}" stroke-width="2.6" stroke-linecap="round"/>')
    p.append(f'<rect x="44" y="52" width="9" height="9" rx="2.2" fill="{st}"/><rect x="52" y="53.6" width="5.5" height="2" rx="1" fill="{st}"/><rect x="52" y="57.4" width="5.5" height="2" rx="1" fill="{st}"/>')
    return f'<g transform="translate({x} {y}) scale({k})">' + ''.join(p) + '</g>'

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
            f'<title>{title}</title>{body}</svg>\n')

os.makedirs('out', exist_ok=True)
files = {}
files['prancheta-icone.svg'] = svg(64, 64, icon(), 'IFB Elétrica')

def lockup(dark=False):
    word, ww = text_path(FS+'archivo-narrow/files/archivo-narrow-latin-700-normal.woff2', 'IFB ELÉTRICA', 44, 84, 47, 2.2)
    sub, sw = text_path(FS+'geist-sans/files/geist-sans-latin-500-normal.woff2', 'cursos de energia · Campus Samambaia', 15.5, 85, 70)
    W = int(84 + max(ww, sw) + 6)
    tc, sc = (WHITE, '#C9D3CC') if dark else (INK, MUTED)
    body = icon(0, 6, dark=dark) + f'<path d="{word}" fill="{tc}"/><path d="{sub}" fill="{sc}"/>'
    return W, body
W, b = lockup(); files['prancheta-horizontal.svg'] = svg(W, 76, b, 'IFB Elétrica · cursos de energia')
W2, b2 = lockup(True); files['prancheta-horizontal-fundo-escuro.svg'] = svg(W2, 76, b2, 'IFB Elétrica · cursos de energia')

for n, s in files.items():
    open('out/' + n, 'w').write(s)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/prancheta-icone-512.png', output_width=512, output_height=512)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/prancheta-icone-192.png', output_width=192, output_height=192)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/favicon-32.png', output_width=32, output_height=32)
cairosvg.svg2png(bytestring=files['prancheta-icone.svg'].encode(), write_to='out/apple-touch-icon.png', output_width=180, output_height=180, background_color='white')
cairosvg.svg2png(bytestring=files['prancheta-horizontal.svg'].encode(), write_to='out/prancheta-horizontal.png', output_width=W*4)
print('ok', W, sorted(os.listdir('out')))
