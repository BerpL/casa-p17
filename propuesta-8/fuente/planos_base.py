"""Herramientas comunes de los planos de la casa P-17 (extraídas del generador de la propuesta 6): geometría del lote, sol y dibujo SVG."""
import math, sys

TH = 42.28                       # norte: grados en sentido horario desde "arriba" del Anexo D
LAT = -16.45                     # latitud aproximada de La Joya
K = 130.29 / 22.99               # puntos del PDF por metro (frente de 22.99 m)
OX, OY = 2.00, 19.10             # origen de la casa dentro del área de vivienda

def G(p):
    x = (p[0] - 410.12) / K; y = (425.92 - p[1]) / K
    return (x - OX, OY - y)

VIV = [G(p) for p in [(410.12, 301.84), (517.52, 310.84), (518.6, 425.8), (410.12, 425.92)]]
LOT = [G(p) for p in [(398.84, 273.64), (528.68, 284.44), (530.06, 430.48), (398.72, 430.48)]]

def rect(r): return [(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])]
def area(r): return (r[2] - r[0]) * (r[3] - r[1])
def shoe(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def ar(R, *ids): return sum((r[4] - r[2]) * (r[5] - r[3]) for r in R if r[0] in ids)
def dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return ((p[0] - a[0]) * dy - (p[1] - a[1]) * dx) / math.hypot(dx, dy)
def inset(poly, d):
    n = len(poly); L = []
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy)
        L.append(((a[0] - dy / l * d, a[1] + dx / l * d), (dx, dy)))
    out = []
    for i in range(n):
        (p, u), (s, v) = L[i - 1], L[i]; cr = u[0] * v[1] - u[1] * v[0]
        t = ((s[0] - p[0]) * v[1] - (s[1] - p[1]) * v[0]) / cr
        out.append((p[0] + t * u[0], p[1] + t * u[1]))
    return out
def retiros(pts, poly=None):
    poly = poly or VIV
    return [min(-dist(p, poly[i], poly[(i + 1) % 4]) for p in pts) for i in range(4)]   # frente, Calle 03, fondo, vecino
def sun(decl, h):
    """h: hora solar. Devuelve (altura, azimut desde el norte en sentido horario)."""
    f, d, H = math.radians(LAT), math.radians(decl), math.radians(15 * (h - 12))
    alt = math.asin(math.sin(f) * math.sin(d) + math.cos(f) * math.cos(d) * math.cos(H))
    az = math.atan2(-math.cos(d) * math.sin(H), math.cos(f) * math.sin(d) - math.sin(f) * math.cos(d) * math.cos(H))
    return math.degrees(alt), math.degrees(az) % 360
AZ_NW = (360 - TH) % 360          # hacia donde mira la fachada principal (jardín y Calle P)
def uv_dir(az):
    b = math.radians(az + TH); return (math.sin(b), -math.cos(b))
def hm(h): return f'{int(h)}:{int(round((h % 1) * 60)):02d}'
W = '#26292b'; GL = '#3c86a6'; FS = '#8d9295'; WOOD = '#a8743f'
COL = {'soc': '#f8f1e4', 'coc': '#f3e6d3', 'dor': '#edf1f6', 'ban': '#dcedf0', 'ser': '#ecece8', 'cir': '#fbf8f2', 'gar': '#e3e0d9'}

class D:
    def __init__(s, x0, y0, x1, y1, S): s.b = (x0, y0, x1, y1); s.S = S; s.e = []
    def X(s, x): return round((x - s.b[0]) * s.S, 2)
    def Y(s, y): return round((y - s.b[1]) * s.S, 2)
    def r(s, x0, y0, x1, y1, f='none', st='none', w=1, rx=0, ex=''):
        s.e.append(f'<rect x="{s.X(min(x0, x1))}" y="{s.Y(min(y0, y1))}" width="{round(abs(x1 - x0) * s.S, 2)}" height="{round(abs(y1 - y0) * s.S, 2)}" fill="{f}" stroke="{st}" stroke-width="{w}" rx="{rx}" {ex}/>')
    def l(s, x0, y0, x1, y1, c=W, w=1, ex=''): s.e.append(f'<line x1="{s.X(x0)}" y1="{s.Y(y0)}" x2="{s.X(x1)}" y2="{s.Y(y1)}" stroke="{c}" stroke-width="{w}" {ex}/>')
    def p(s, pts, f='none', st='none', w=1, ex=''): s.e.append('<polygon points="' + ' '.join(f'{s.X(a)},{s.Y(b)}' for a, b in pts) + f'" fill="{f}" stroke="{st}" stroke-width="{w}" {ex}/>')
    def c(s, x, y, r, f='none', st=FS, w=1): s.e.append(f'<circle cx="{s.X(x)}" cy="{s.Y(y)}" r="{round(r * s.S, 2)}" fill="{f}" stroke="{st}" stroke-width="{w}"/>')
    def t(s, x, y, tx, z=12, w=400, c='#24282a', a='middle', rot=0, halo=True):
        ro = f' transform="rotate({rot} {s.X(x)} {s.Y(y)})"' if rot else ''
        ha = ' paint-order="stroke" stroke="#fff" stroke-opacity=".8" stroke-width="3" stroke-linejoin="round"' if halo else ''
        s.e.append(f'<text x="{s.X(x)}" y="{s.Y(y)}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}"{ro}{ha}>{tx}</text>')
    def raw(s, x): s.e.append(x)
    def svg(s, label):
        w = (s.b[2] - s.b[0]) * s.S; h = (s.b[3] - s.b[1]) * s.S
        return f'<svg viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{label}">' + ''.join(s.e) + '</svg>'

def north(g, x, y, r):
    a = math.radians(TH); d = (math.sin(a), -math.cos(a)); n = (-d[1], d[0])
    g.c(x, y, r * 1.05, '#fff', '#b9bdbf', 1)
    g.p([(x + d[0] * r, y + d[1] * r), (x - d[0] * r * .7 + n[0] * r * .42, y - d[1] * r * .7 + n[1] * r * .42), (x - d[0] * r * .3, y - d[1] * r * .3), (x - d[0] * r * .7 - n[0] * r * .42, y - d[1] * r * .7 - n[1] * r * .42)], W)
    g.t(x + d[0] * (r * 1.55), y + d[1] * (r * 1.55) + r * .22, 'N', 15, 700)

def lab(g, x, y, lines):
    yy = y
    for i, (tx, z, w) in enumerate(lines):
        g.t(x, yy, tx, z, w); yy += (z + 3.5) / g.S
def room_label(g, x, y, name, area=None, dims=None, sub=None, z=13):
    L = [(name, z, 650)]
    if sub: L.append((sub, 10.5, 400))
    if area is not None: L.append((f'{area:.1f} m²', 10.5, 400))
    if dims: L.append((dims, 9.5, 400))
    lab(g, x, y, L)

# aberturas: los muros van a lo largo de v ("V") o de u ("H")
def cutV(g, u0, u1, v0, v1, f='#fbf8f2'): g.r(u0 - .01, v0, u1 + .01, v1, f)
def cutH(g, u0, u1, v0, v1, f='#fbf8f2'): g.r(u0, v0 - .01, u1, v1 + .01, f)
def winV(g, u0, u1, v0, v1, alta=False):
    g.r(u0, v0, u1, v1, '#fff', W, .8); m = (u0 + u1) / 2
    g.l(m, v0, m, v1, GL, 2.2, 'stroke-dasharray="6 4"' if alta else '')
def winH(g, u0, u1, v0, v1, alta=False):
    g.r(u0, v0, u1, v1, '#fff', W, .8); m = (v0 + v1) / 2
    g.l(u0, m, u1, m, GL, 2.2, 'stroke-dasharray="6 4"' if alta else '')
def mampV(g, u0, u1, v0, v1, n):
    g.r(u0, v0, u1, v1, '#fff', W, .8); m = (u0 + u1) / 2; st = (v1 - v0) / n
    for i in range(n):
        o = -.045 if i % 2 == 0 else .045
        g.l(m + o, v0 + i * st + (0 if i == 0 else -.06), m + o, v0 + (i + 1) * st + (0 if i == n - 1 else .06), GL, 2.4)
def _arc(g, H, T, C, w):
    cr = (T[0] - H[0]) * (C[1] - H[1]) - (T[1] - H[1]) * (C[0] - H[0])
    g.l(H[0], H[1], T[0], T[1], '#55595c', 1.6)
    g.raw(f'<path d="M {g.X(T[0])} {g.Y(T[1])} A {w * g.S:.1f} {w * g.S:.1f} 0 0 {1 if cr > 0 else 0} {g.X(C[0])} {g.Y(C[1])}" fill="none" stroke="#a3a8ab" stroke-width="1"/>')
def doorV(g, u0, u1, v0, v1, hinge, side, f='#fbf8f2'):
    """Puerta en muro a lo largo de v. hinge: 0 = bisagra en v0, 1 = en v1. side: +1 abre hacia +u."""
    cutV(g, u0, u1, v0, v1, f); w = v1 - v0; uf = u1 if side > 0 else u0
    hv, cv = (v0, v1) if hinge == 0 else (v1, v0)
    _arc(g, (uf, hv), (uf + side * w, hv), (uf, cv), w)
def doorH(g, u0, u1, v0, v1, hinge, side, f='#fbf8f2'):
    """Puerta en muro a lo largo de u. hinge: 0 = bisagra en u0, 1 = en u1. side: +1 abre hacia +v."""
    cutH(g, u0, u1, v0, v1, f); w = u1 - u0; vf = v1 if side > 0 else v0
    hu, cu = (u0, u1) if hinge == 0 else (u1, u0)
    _arc(g, (hu, vf), (hu, vf + side * w), (cu, vf), w)

F = '#fff'
def bed(g, x, y, w, h, head):
    g.r(x, y, x + w, y + h, F, FS, 1, 3)
    if head == 'l': g.r(x + .08, y + .1, x + .5, y + h / 2 - .05, '#eef0f2', FS, .7, 3); g.r(x + .08, y + h / 2 + .05, x + .5, y + h - .1, '#eef0f2', FS, .7, 3)
    if head == 'b': g.r(x + .1, y + h - .5, x + w / 2 - .05, y + h - .08, '#eef0f2', FS, .7, 3); g.r(x + w / 2 + .05, y + h - .5, x + w - .1, y + h - .08, '#eef0f2', FS, .7, 3)
    if head == 't': g.r(x + .1, y + .08, x + w / 2 - .05, y + .5, '#eef0f2', FS, .7, 3); g.r(x + w / 2 + .05, y + .08, x + w - .1, y + .5, '#eef0f2', FS, .7, 3)
def wc(g, x, y, d):   # d: 'r' tanque a la derecha, 'l', 't', 'b'
    if d == 'r': g.r(x + .45, y, x + .65, y + .42, F, FS); g.c(x + .24, y + .21, .2, F, FS)
    if d == 'l': g.r(x, y, x + .2, y + .42, F, FS); g.c(x + .41, y + .21, .2, F, FS)
    if d == 't': g.r(x, y, x + .42, y + .2, F, FS); g.c(x + .21, y + .41, .2, F, FS)
    if d == 'b': g.r(x, y + .45, x + .42, y + .65, F, FS); g.c(x + .21, y + .24, .2, F, FS)
def sink(g, x, y, w, h): g.r(x, y, x + w, y + h, F, FS, 1, 2); g.c(x + w / 2, y + h / 2, min(w, h) * .3, 'none', FS)
def shower(g, x0, y0, x1, y1): g.r(x0, y0, x1, y1, '#eef7f8', FS); g.l(x0, y0, x1, y1, '#c7d6d9', .8); g.l(x0, y1, x1, y0, '#c7d6d9', .8)
def car(g, x, y, l=5.3, w=1.9): g.r(x, y, x + l, y + w, F, FS, 1.2, 9); g.r(x + 1.35, y + .17, x + 3.3, y + w - .17, '#e9edf0', FS, .9, 5)
def chain_h(g, xs, y, up=True):
    for a, b in zip(xs, xs[1:]): g.l(a, y, b, y, '#777', .8); g.t((a + b) / 2, y - .14 if up else y + .42, f'{b - a:.2f}', 10.5, 400, '#444')
    for a in xs: g.l(a, y - .14, a, y + .14, '#777', 1)
def chain_v(g, ys, x, left=True):
    for a, b in zip(ys, ys[1:]): g.l(x, a, x, b, '#777', .8); g.t(x - .14 if left else x + .42, (a + b) / 2, f'{b - a:.2f}', 10.5, 400, '#444', rot=-90)
    for a in ys: g.l(x - .14, a, x + .14, a, '#777', 1)
def mampH(g, u0, u1, v0, v1, n):
    g.r(u0, v0, u1, v1, '#fff', W, .8); m = (v0 + v1) / 2; st = (u1 - u0) / n
    for i in range(n):
        o = -.045 if i % 2 == 0 else .045
        g.l(u0 + i * st + (0 if i == 0 else -.06), m + o, u0 + (i + 1) * st + (0 if i == n - 1 else .06), m + o, GL, 2.4)
def carV(g, x, y, l=5.3, w=1.9): g.r(x, y, x + w, y + l, F, FS, 1.2, 9); g.r(x + .17, y + 2.0, x + w - .17, y + 3.95, '#e9edf0', FS, .9, 5)
def rooms(g, R):
    for _, c, x0, y0, x1, y1 in R: g.r(x0, y0, x1, y1, COL[c])
def slats(g, r, along_u, col=WOOD, w=2.0, op=.55):
    n = int(((r[3] - r[1]) if along_u else (r[2] - r[0])) / .45)
    for i in range(n + 1):
        t = .12 + i * .45
        if along_u and r[1] + t < r[3]: g.l(r[0], r[1] + t, r[2], r[1] + t, col, w, f'stroke-opacity="{op}"')
        if not along_u and r[0] + t < r[2]: g.l(r[0] + t, r[1], r[0] + t, r[3], col, w, f'stroke-opacity="{op}"')
    g.r(*r, 'none', col, 2.2)
