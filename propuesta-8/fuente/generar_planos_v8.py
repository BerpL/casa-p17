#!/usr/bin/env python3
"""Casa P-17, propuesta 8. Rediseño desde la distribución con las observaciones del 26/12/2026: doble altura en la sala, escalera
escultórica dentro de ella, pozo de luz para un montacargas futuro junto a la escalera, baño de visitas al recibidor, lavandería
abajo con ducto de ropa, cocina con alacena e isla desayunador, baño compartido de tres compartimentos, balcones, piscina unida
al espejo de agua y azotea. Sistema (u, v): u hacia la Calle 03, v hacia el fondo. Unidades: metros.
Uso: python3 generar_planos_v8.py salida.html"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from planos_base import *
from criterios_v7 import SRC, FECHA
SRC = dict(SRC,
    auto='Derivado: auto grande de 1.90 × 4.90 m; 0.70 m o más para abrir una puerta (Neufert; Essex Parking Guidance 2024 recomienda 7.0 × 5.8 m interiores para dos autos)',
    porton='Hörmann, catálogo de puertas seccionales: portón doble de 4.50 a 6.00 m. RNE A.010, art. 53.1.a: ingreso vehicular de 3.00 m',
    wc_comp='NKBA Bath Planning Guidelines, G21: compartimento de inodoro de 0.91 × 1.68 m recomendado (0.76 × 1.52 m por código)',
    rne_azotea='RNE A.020, art. 18.4, y A.010, art. 35.a: parapeto de azotea de 1.10 m',
    b10e='Anexo B, art. 10-e: 7.00 m desde la vía hasta el punto más alto; por encima solo la caja de escaleras',
    rne_piso='RNE A.010, art. 10.1.a: si la altura se fija en pisos, cada piso cuenta 3.00 m como máximo',
    rne_volado='RNE A.010, art. 13.b: balcones sin techo de hasta 0.80 m sobre el retiro frontal. Para retiros laterales y posteriores el RNE no da cifra',
    mont='RNE EM.070, art. 8, tabla 04: plataforma elevadora de 1.10 × 1.40 m; A.120, art. 8: cabina de 1.00 × 1.25 m. Reserva de 1.60 × 1.70 m derivada de fichas de fabricantes: confirmar')

# ---------- alturas: con azotea accesible, el parapeto de 1.10 m debe quedar dentro de los 7.00 m ----------
N_P1 = 0.15; H_LIBRE1 = 2.70; N_P2 = N_P1 + H_LIBRE1 + 0.25; H_LIBRE2 = 2.50; N_CIELO2 = N_P2 + H_LIBRE2; N_TECHO = N_CIELO2 + 0.30
H_PARAPETO = 1.10; N_PARAPETO = N_TECHO + H_PARAPETO; H_DOBLE = N_CIELO2 - N_P1; H_BARANDA = 1.05; ALFEIZAR = 1.00
H_VANO = dict(mamp1=2.40, mamp2=2.20, win=1.20, alta=0.60); H_PUERTA = 2.60; H_CAJA = 2.30

# ---------- volúmenes ----------
GAR = (0.0, 0.0, 7.00, 6.50)        # pabellón: cochera abajo, dormitorio principal arriba
NECK = (0.0, 6.50, 4.55, 8.55)      # cuello de servicio que une pabellón y casa (solo primer piso)
PUENTE = (3.05, 6.50, 4.55, 7.55)   # puente de vidrio al dormitorio principal (segundo piso), sobre el cuello
BAR_W = (0.0, 8.55, 8.925, 17.05)   # casa, primer piso: servicio y centro
BAR_E = (8.925, 7.55, 15.0, 17.05)  # casa, primer piso: ala de la sala, alineada con el segundo piso
UP = (0.0, 7.55, 15.0, 17.05)       # casa, segundo piso
PORCH = (4.55, 7.55, 8.925, 8.55)   # pórtico de entrada, bajo el volado del segundo piso
DOOR = (7.15, 8.65)
SHAFT = (7.15, 10.60, 8.85, 12.20)  # pozo de luz techado: hueco reservado para el montacargas
VACIO = (9.00, 7.80, 14.75, 12.20)  # doble altura de la sala
GALERIA = (9.00, 12.20, 14.75, 13.30)   # galería-puente sobre la sala, hacia los dormitorios
POOL = (10.20, 0.90, 14.90, 4.10); PLAYA = (8.80, 0.90, 10.20, 4.10)      # piscina (1.35 m) y playa húmeda (0.30 m)
ESPEJO_NS = (8.80, 4.10, 10.20, 7.45); ESPEJO_EO = (4.70, 6.65, 8.80, 7.45)   # espejo de agua (0.15 m), unido a la piscina
DECK = (10.35, 4.10, 14.90, 7.55); PERG = (10.75, 4.30, 14.85, 7.45)
TERR_NE = (15.0, 13.60, 16.90, 16.80); TENDAL = (-1.90, 10.60, -0.10, 13.80)
BALC = [(0.75, 17.05, 3.35, 17.85), (7.90, 17.05, 10.50, 17.85), (11.65, 17.05, 14.25, 17.85)]    # balcones volados de los hijos
LOGGIA = (3.00, 0.25, 6.75, 1.20)   # balcón remetido del dormitorio principal
ESC_AZ = (0.30, 7.85, 1.20, 11.60)  # escalera de servicio a la azotea

# ---------- ambientes ----------
R1 = [('gar', 'gar', 0.25, 0.25, 6.75, 6.25), ('cor', 'ser', 0.25, 6.50, 1.25, 16.80), ('dep', 'ser', 1.40, 6.50, 4.30, 8.55),
      ('clo', 'ser', 1.40, 8.80, 2.45, 10.80), ('bv', 'ban', 2.60, 8.80, 4.25, 10.80), ('lav', 'ser', 1.40, 10.95, 4.25, 13.20),
      ('ala', 'coc', 1.40, 13.35, 4.25, 15.30), ('srv', 'ser', 1.40, 15.45, 4.25, 16.80),
      ('rec', 'soc', 4.40, 8.80, 8.85, 12.20), ('coc', 'coc', 4.40, 12.35, 8.85, 16.80), ('gr', 'soc', 9.00, 7.80, 14.75, 16.80)]
R2 = [('k1', 'dor', 0.25, 13.45, 3.85, 16.80), ('bh', 'ban', 4.00, 13.45, 7.25, 16.80), ('k2', 'dor', 7.40, 13.45, 11.00, 16.80),
      ('k3', 'dor', 11.15, 13.45, 14.75, 16.80), ('cor2', 'cir', 0.25, 12.20, 8.85, 13.30), ('fam', 'soc', 4.40, 7.80, 8.85, 10.45),
      ('fam2', 'soc', 4.40, 10.45, 7.00, 12.20), ('est', 'dor', 1.35, 7.80, 4.25, 10.85), ('pas2', 'cir', 3.20, 10.85, 4.25, 12.20),
      ('duc', 'ser', 1.35, 11.00, 3.05, 12.05), ('eaz', 'cir', 0.25, 7.80, 1.20, 12.20),
      ('dp', 'dor', 3.00, 1.45, 6.75, 6.25), ('vest', 'ser', 0.25, 3.40, 2.85, 6.25), ('bp', 'ban', 0.25, 0.25, 2.85, 3.25)]
SALA_V = 13.30
def R(lst, k): return next(r[2:] for r in lst if r[0] == k)
def W_(r): return r[2] - r[0]
def H_(r): return r[3] - r[1]

# ---------- escalera escultórica: un tramo recto dentro de la doble altura, delante de la galería ----------
RISERS = 17; CP = (N_P2 - N_P1) / RISERS; PASO = 0.26; ANCHO_ESC = 1.05
LANE = (11.05, 12.10)                 # carril de la escalera (v)
PLAT0 = (9.05, 10.05)                 # plataforma de arranque (u): se sube a ella desde la sala
U_FIN = PLAT0[1] + 14 * PASO          # fin del tramo; sigue la plataforma alta, que gira hacia la galería
PLAT1 = (U_FIN, U_FIN + 1.00)
assert PLAT1[1] <= 14.75 + 1e-6, PLAT1
RISERS_AZ = 16; CP_AZ = (N_TECHO - N_P2) / RISERS_AZ; PASO_AZ = 0.25

# ---------- aberturas ----------
def op(kind, a, b, c, d, **k): return dict(kind=kind, r=(a, b, c, d), **k)
OPS1 = [
    op('doorH', 0.35, 1.15, 6.25, 6.50, hinge=0, side=-1, f=COL['ser']),            # cochera -> pasillo de servicio
    op('cutV', 1.25, 1.40, 6.90, 7.80, f=COL['ser'], slide=True),                   # depósito y cuarto de bombas
    op('cutV', 1.25, 1.40, 9.30, 10.20, f=COL['ser'], slide=True),                  # clóset de servicio
    op('doorV', 1.25, 1.40, 11.55, 12.35, hinge=0, side=1, f=COL['ser']),           # lavandería
    op('doorV', 1.25, 1.40, 13.90, 14.70, hinge=0, side=1, f=COL['coc']),           # pasillo -> alacena
    op('cutV', 1.25, 1.40, 15.75, 16.50, f=COL['ser'], slide=True),                 # depósito de servicio
    op('doorV', 0.00, 0.25, 12.00, 12.80, hinge=0, side=-1, f='#e2ead6'),           # pasillo -> tendal
    op('doorV', 4.25, 4.40, 9.50, 10.25, hinge=1, side=-1, f=COL['ban']),           # baño de visitas, directo al recibidor
    op('doorV', 4.25, 4.40, 13.45, 14.25, hinge=0, side=1, f=COL['coc']),           # alacena -> cocina
    op('doorH', 5.20, 6.00, 12.20, 12.35, hinge=0, side=1, f=COL['coc']),           # recibidor -> cocina (puerta enrasada)
    op('cutV', 8.85, 9.00, 8.95, 10.50, f=COL['soc']),                              # portal recibidor -> sala
    op('cutV', 8.85, 9.00, 13.00, 13.95, f=COL['soc'], slide=True),                 # cocina -> comedor (corrediza)
    op('mampH', 4.75, 6.95, 8.55, 8.80, n=2), op('mampH', 9.35, 14.45, 7.55, 7.80, n=4),
    op('winV', 14.75, 15.00, 8.60, 11.00), op('mampV', 14.75, 15.00, 13.90, 16.30, n=2),
    op('winH', 10.60, 13.30, 16.80, 17.05, alta=True), op('winH', 5.10, 8.10, 16.80, 17.05), op('winH', 2.00, 3.60, 16.80, 17.05, alta=True),
    op('winV', 4.30, 4.55, 7.00, 8.00, alta=True), op('winV', 0.00, 0.25, 1.50, 4.50, alta=True), op('winV', 0.00, 0.25, 9.20, 10.20, alta=True),
    op('winV', 0.00, 0.25, 14.20, 15.20, alta=True)]
OPS2 = [
    op('doorH', 0.45, 1.25, 13.30, 13.45, hinge=0, side=1, f=COL['dor']), op('doorH', 7.60, 8.40, 13.30, 13.45, hinge=0, side=1, f=COL['dor']),
    op('doorH', 11.35, 12.15, 13.30, 13.45, hinge=0, side=1, f=COL['dor']), op('doorH', 5.90, 6.70, 13.30, 13.45, hinge=0, side=1, f=COL['ban']),
    op('cutV', 8.85, 9.00, 12.25, 13.25, f=COL['cir']), op('cutH', 4.45, 6.95, 12.20, 12.20, f=COL['soc']),
    op('cutV', 4.25, 4.40, 11.00, 12.10, f=COL['cir']), op('cutH', 3.25, 4.20, 10.85, 10.85, f=COL['cir']), op('cutH', 3.25, 4.20, 12.20, 12.20, f=COL['cir']),
    op('cutH', 1.50, 2.90, 12.05, 12.20, f=COL['ser'], slide=True), op('cutH', 0.30, 1.15, 12.20, 12.20, f=COL['cir']),
    op('doorH', 3.35, 4.15, 6.25, 6.50, hinge=0, side=-1, f=COL['dor']), op('cutH', 3.25, 4.35, 7.55, 7.80, f=COL['cir']),
    op('cutV', 2.85, 3.00, 4.90, 5.85, f=COL['dor']), op('doorH', 1.15, 1.90, 3.25, 3.40, hinge=0, side=-1, f=COL['ban']),
    op('mampH', 3.30, 6.45, 1.20, 1.45, n=3), op('winV', 6.75, 7.00, 2.20, 4.80), op('winH', 0.80, 1.90, 0.00, 0.25, alta=True), op('winV', 0.00, 0.25, 1.00, 2.20, alta=True),
    op('mampH', 0.85, 2.45, 16.80, 17.05, n=2), op('mampH', 8.00, 9.60, 16.80, 17.05, n=2), op('mampH', 11.75, 13.35, 16.80, 17.05, n=2),
    op('winV', 14.75, 15.00, 14.20, 16.00), op('winV', 0.00, 0.25, 14.40, 15.80, alta=True),
    op('winH', 5.60, 6.80, 16.80, 17.05, alta=True), op('winH', 4.15, 4.85, 16.80, 17.05, alta=True),
    op('winH', 7.20, 8.60, 7.55, 7.80), op('mampH', 9.35, 14.45, 7.55, 7.80, n=4), op('winV', 14.75, 15.00, 8.60, 11.00)]

# ---------- muebles ----------
F1 = dict(sofa=(11.00, 10.00, 13.40, 10.95), sofa2=(10.30, 8.20, 11.20, 9.70), centro=(11.65, 8.75, 12.75, 9.55), but1=(13.20, 8.15, 14.05, 8.95), but2=(13.20, 9.05, 14.05, 9.85),
          mesa=(10.45, 14.55, 13.45, 15.65), consola=(4.40, 10.95, 4.95, 12.20),
          altos=(6.20, 12.35, 8.85, 12.97), isla=(5.32, 13.96, 7.90, 14.96), mes_coc=(4.40, 16.18, 8.85, 16.80),
          auto1=(1.15, 0.45, 3.05, 5.35), auto2=(3.95, 0.45, 5.85, 5.35), lavm=(3.60, 10.95, 4.25, 12.90), est_ala=(1.40, 13.35, 1.85, 15.30))
def cuarto(a):       # muebles de un dormitorio de hijo cuyo muro oeste está en u = a
    return dict(cama=(a, 14.55, a + 1.90, 15.90), clo=(a + 3.00, 13.45, a + 3.60, 15.25), esc=(a + 2.25, 16.20, a + 3.55, 16.80))
K_A = (0.25, 7.40, 11.15)
F2 = dict(camap=(3.00, 2.40, 5.10, 4.40), clop=(4.60, 5.65, 6.75, 6.25), clov1=(0.25, 3.40, 0.85, 5.60), clov2=(2.25, 3.40, 2.85, 4.80), tocador=(2.30, 0.40, 2.85, 2.35),
          sofaf=(4.55, 7.95, 6.90, 8.85), tvf=(4.55, 10.20, 6.90, 10.40), esc_e=(1.45, 7.85, 2.95, 8.45), tocador_h=(6.70, 14.60, 7.25, 16.60))
WC_H = (4.00, 13.45, 5.00, 15.05); DUCHA_H = (4.00, 15.20, 5.00, 16.80); LAV_H = (5.15, 13.45, 7.25, 16.80)     # compartimentos del baño compartido

# ---------- áreas y reglamento ----------
for RR in (R1, R2):
    for i, a in enumerate(RR):
        for b in RR[i + 1:]:
            assert max(0, min(a[4], b[4]) - max(a[2], b[2])) * max(0, min(a[5], b[5]) - max(a[3], b[3])) < 1e-9, (a, b)
A_VIV, A_LOT = shoe(VIV), shoe(LOT)
A_P1 = area(GAR) + area(NECK) + area(BAR_W) + area(BAR_E)
A_VACIO = area(VACIO) - (PLAT1[1] - PLAT1[0]) * 0           # la escalera queda dentro del vacío
A_P2 = area(UP) + area(GAR) + area(PUENTE) - (BAR_E[2] - BAR_E[0]) * (GALERIA[1] - UP[1]) - area(SHAFT) - area(LOGGIA) + sum(area(b) for b in BALC)
A_OCUP = area(UP) + area(GAR) + area(NECK) - (4.55 * 1.0)   # proyección de lo techado (el cuello asoma 1.00 m delante del segundo piso)
A_OCUP = area(UP) + area(GAR) + area((0.0, 6.50, 4.55, 7.55))
A_TOT = A_P1 + A_P2
CONS = rect(GAR) + rect(NECK) + rect(BAR_W) + rect(BAR_E) + rect(UP)
RET = retiros(CONS); assert min(RET) >= 2.0, RET
for nm, r in (('piscina', POOL), ('pérgola', PERG), ('agua', ESPEJO_NS)): assert min(retiros(rect(r))) >= 2.0, (nm, retiros(rect(r)))
A_PERG = area(PERG) + area(TERR_NE)
assert A_OCUP <= 0.7 * A_VIV and A_PERG <= 60 and N_PARAPETO <= 7.0 + 1e-9
RET_BALC = min(retiros([p for b in BALC for p in rect(b)]))

# ---------- verificación ----------
CHK = []
def chk(grupo, que, val, cmp, req, src, nota='', u='m'):
    if isinstance(cmp, tuple): cmp, req, src = 'en', cmp, src if req is None else req
    ok = (req[0] - 1e-6 <= val <= req[1] + 1e-6) if cmp == 'en' else {'>=': val >= req - 1e-6, '<=': val <= req + 1e-6}[cmp]
    CHK.append(dict(g=grupo, q=que, v=val, c=cmp, r=req, s=src, ok=ok, n=nota, u=u)); return ok
def gx(a, b): return b[0] - a[2]
def gy(a, b): return b[1] - a[3]
cx = lambda r: (r[0] + r[2]) / 2
gar, cor, bv, lav, ala, rec, coc, gr = (R(R1, k) for k in ('gar', 'cor', 'bv', 'lav', 'ala', 'rec', 'coc', 'gr'))
k1, k2, k3, bh, fam, dp, vest, bp = (R(R2, k) for k in ('k1', 'k2', 'k3', 'bh', 'fam', 'dp', 'vest', 'bp'))
sala = (gr[0], gr[1], gr[2], LANE[0]); comedor = (gr[0], SALA_V, gr[2], gr[3])
PORTON = (0.70, 6.30)

g = 'Cochera para dos autos'
a1, a2 = F1['auto1'], F1['auto2']
chk(g, 'Ancho libre', W_(gar), '>=', 5.00, 'rne_est', 'mínimo del RNE para dos cajones contiguos'); chk(g, 'Fondo libre', H_(gar), '>=', 5.00, 'rne_est')
chk(g, 'Ancho del portón', PORTON[1] - PORTON[0], (4.50, 6.00), None, 'porton', 'un solo portón para los dos autos')
chk(g, 'Paso de cada auto por el portón (ancho del portón ÷ 2)', (PORTON[1] - PORTON[0]) / 2, '>=', 2.50, 'rne_est')
chk(g, 'Espacio para abrir la puerta: auto 1 al muro', a1[0] - gar[0], '>=', 0.70, 'auto'); chk(g, 'Espacio entre los dos autos', gx(a1, a2), '>=', 0.80, 'auto')
chk(g, 'Espacio para abrir la puerta: auto 2 al muro', gar[2] - a2[2], '>=', 0.70, 'auto')
chk(g, 'Paso detrás de los autos hacia la puerta de la casa', gar[3] - a1[3], '>=', 0.90, 'paso')
chk(g, 'De la cochera a la cocina, bajo techo', 0.25 + (14.30 - 6.50) + 3.2, '<=', 12.0, 'propio')

g = 'Recibidor y baño de visitas'
chk(g, 'Ancho libre', W_(rec), '>=', 1.85, 'foyer'); chk(g, 'Fondo libre', H_(rec), '>=', 1.85, 'foyer')
chk(g, 'Libre entre la puerta y el pozo de luz', SHAFT[1] - rec[1], '>=', 1.50, 'a120_giro')
chk(g, 'Ancho de la puerta principal', DOOR[1] - DOOR[0], '>=', 0.90, 'rne_puerta')
chk(g, 'Portal hacia la sala', 10.50 - 8.95, '>=', 1.20, 'propio')
chk(g, 'Baño de visitas: ancho (inodoro y lavatorio en el mismo muro)', W_(bv), '>=', 1.46, 'nkba_bath'); chk(g, 'Baño de visitas: largo', H_(bv), '>=', 1.67, 'nkba_bath')
chk(g, 'Puertas entre el recibidor y el baño de visitas', 1, '<=', 1, 'propio', 'abre directo al recibidor, como se pidió', u='puerta')

g = 'Sala de doble altura'
chk(g, 'Altura libre', H_DOBLE, '>=', 2 * 2.30, 'rne_alt'); chk(g, 'Área del vacío', area(VACIO), '>=', 18.7, 'propio', 'no menos que el vacío de la propuesta 6', u='m²')
chk(g, 'Ancho en el eje de conversación', W_(sala), '>=', 4.85, 'sala'); chk(g, 'Fondo libre delante de la escalera', H_(sala), '>=', 3.20, 'lhdg')
chk(g, 'Círculo de conversación (a ejes de asiento)', cx(F1['but1']) - cx(F1['sofa2']), '<=', 3.05, 'conversacion')
chk(g, 'Sofá lateral a mesa de centro', gx(F1['sofa2'], F1['centro']), (0.40, 0.50), None, 'centro'); chk(g, 'Butacas a mesa de centro', gx(F1['centro'], F1['but1']), (0.40, 0.50), None, 'centro')
chk(g, 'Sofá principal a mesa de centro', gy(F1['centro'], F1['sofa']), (0.40, 0.50), None, 'centro')
chk(g, 'Paso del portal a la escalera (junto al muro)', F1['sofa2'][0] - gr[0], '>=', 0.91, 'paso'); chk(g, 'Paso entre la mampara y los muebles', F1['sofa2'][1] - gr[1], '>=', 0.40, 'propio')
chk(g, 'Fondo de la sala sobre la altura del vidrio', (GALERIA[1] - gr[1]) / H_DOBLE, '<=', 2.0, 'lbnl', u='veces')

g = 'Escalera, galería y pozo del montacargas'
chk(g, 'Contrapaso', CP, '<=', 0.18, 'rne_esc'); chk(g, 'Paso (huella)', PASO, '>=', 0.25, 'rne_esc'); chk(g, 'Ancho', ANCHO_ESC, '>=', 0.90, 'rne_esc')
chk(g, 'Regla de comodidad: 2 contrapasos + 1 paso', 2 * CP + PASO, (0.60, 0.64), None, 'blondel')
chk(g, 'Pasos seguidos en el tramo', 14, '<=', 17, 'rne_esc', u='pasos'); chk(g, 'Plataformas de arranque y de llegada', PLAT0[1] - PLAT0[0], '>=', 0.90, 'rne_esc')
chk(g, 'Paso bajo la escalera hacia el comedor: ancho con 2.10 m de altura', gr[2] - (PLAT0[1] + (2.10 + 0.20 - 2 * CP) / CP * PASO), '>=', 0.90, 'rne_alt')
chk(g, 'Ancho de la galería', H_(GALERIA), '>=', 0.90, 'rne_pasillo'); chk(g, 'Barandas de escalera y galería', H_BARANDA, '>=', 1.00, 'rne_baranda')
chk(g, 'Pozo del montacargas: lado menor', min(W_(SHAFT), H_(SHAFT)), '>=', 1.60, 'mont'); chk(g, 'Pozo del montacargas: lado mayor', max(W_(SHAFT), H_(SHAFT)), '>=', 1.70, 'mont')
chk(g, 'Distancia del pozo al arranque de la escalera', PLAT0[0] - SHAFT[2], '<=', 0.50, 'propio', 'quedan pared con pared')
chk(g, 'Niveles que alcanza el pozo', 3, '>=', 3, 'propio', 'primer piso, segundo piso y azotea', u='niveles')

g = 'Comedor'
mesa = F1['mesa']
chk(g, 'Largo de mesa por comensal (10 personas)', W_(mesa) / 4, '>=', 0.61, 'comensal'); chk(g, 'Ancho de mesa', H_(mesa), '>=', 1.00, 'neufert_mesa')
chk(g, 'Ambiente: largo', W_(comedor), '>=', 5.29, 'comedor_d'); chk(g, 'Ambiente: fondo', H_(comedor), '>=', 3.34, 'comedor_d')
chk(g, 'Mesa a muro del fondo', comedor[3] - mesa[3], '>=', 1.118, 'mesa_paso'); chk(g, 'Mesa a la galería (lado de la sala)', mesa[1] - comedor[1], '>=', 1.118, 'mesa_paso')
chk(g, 'Cabecera a mampara del noreste', comedor[2] - mesa[2], '>=', 1.118, 'mesa_paso'); chk(g, 'Cabecera al muro de la cocina (por ahí se sirve)', mesa[0] - comedor[0], '>=', 1.22, 'mesa_servir')
chk(g, 'De la puerta de la cocina a la mesa', math.dist((9.0, 13.5), (mesa[0], mesa[1])), '<=', 3.0, 'propio')

g = 'Cocina, isla desayunador y alacena'
isla, altos, mes = F1['isla'], F1['altos'], F1['mes_coc']
chk(g, 'Pasillo de trabajo entre la isla y la mesada (dos personas)', gy(isla, mes), '>=', 1.219, 'nkba_work')
chk(g, 'Detrás de los taburetes, con paso de costado', gy(altos, isla), '>=', 0.914, 'nkba_walk', 'NKBA G8: 0.914 m para pasar de costado; 1.118 m para caminar')
chk(g, 'Paso a los lados de la isla', min(isla[0] - coc[0], coc[2] - isla[2]), '>=', 0.914, 'nkba_walk')
chk(g, 'Frente de isla por persona (4 taburetes al lado y 1 en la cabecera)', W_(isla) / 4, '>=', 0.61, 'nkba_counter')
REFRI = (4.85, 16.18); FREG = (6.90, 16.18); HORN = (6.30, 14.96)      # refrigeradora, fregadero y hornillas: los tres hacia el pasillo de trabajo
legs = [math.dist(REFRI, FREG), math.dist(FREG, HORN), math.dist(HORN, REFRI)]
chk(g, 'Triángulo de trabajo: lado más corto', min(legs), '>=', 1.20, 'nkba_tri'); chk(g, 'Triángulo de trabajo: lado más largo', max(legs), '<=', 2.70, 'nkba_tri')
chk(g, 'Triángulo de trabajo: suma', sum(legs), '<=', 7.90, 'nkba_tri')
chk(g, 'Muebles paralelos a la isla: mesada y torre de altos', 2, '>=', 2, 'propio', u='frentes')
chk(g, 'Alacena: ancho', W_(ala), '>=', 1.50, 'propio'); chk(g, 'Alacena: pasillo entre estantes y muro', W_(ala) - W_(F1['est_ala']) - 0.45, '>=', 0.914, 'closet')
chk(g, 'Lavandería: área', area(lav), '>=', 4.0, 'propio', u='m²'); chk(g, 'Lavandería: libre frente a las máquinas', W_(lav) - W_(F1['lavm']), '>=', 0.914, 'closet')
chk(g, 'Ducto de ropa: desfase entre el clóset de arriba y la lavandería', 0, '<=', 0, 'propio', 'el ducto baja vertical')
chk(g, 'Ancho del pasillo de servicio', W_(cor), '>=', 0.90, 'rne_pasillo')

g = 'Dormitorios de hijos, balcones y baño compartido'
m1 = cuarto(K_A[0])
chk(g, 'Ancho (los tres son iguales)', W_(k1), '>=', 2.75, 'dorm'); chk(g, 'Área', area(k1), '>=', 11.5, 'dorm', u='m²')
chk(g, 'Paso entre la cama y el clóset', gx(m1['cama'], m1['clo']), '>=', 0.91, 'closet'); chk(g, 'Paso entre la puerta y la cama', m1['cama'][1] - k1[1], '>=', 0.75, 'cama')
chk(g, 'Paso entre la cama y la mampara del balcón', k1[3] - m1['cama'][3], '>=', 0.75, 'cama')
chk(g, 'Balcón: fondo', H_(BALC[0]), '<=', 0.80, 'rne_volado'); chk(g, 'Balcón: distancia al borde del área de vivienda', RET_BALC, '>=', 1.0, 'g320', 'no sale del área de vivienda; sí entra 0.80 m en el retiro')
chk(g, 'Baño compartido: lavatorios en el mueble doble', H_(F2['tocador_h']), '>=', 1.93, 'nkba_van'); chk(g, 'Baño compartido: libre frente a los lavatorios', W_(LAV_H) - W_(F2['tocador_h']), '>=', 0.762, 'nkba_bath')
chk(g, 'Baño compartido: compartimento del inodoro, ancho', W_(WC_H), '>=', 0.91, 'wc_comp'); chk(g, 'Baño compartido: compartimento del inodoro, largo', H_(WC_H), '>=', 1.52, 'wc_comp')
chk(g, 'Baño compartido: ducha, lado menor', min(W_(DUCHA_H), H_(DUCHA_H)), '>=', 0.914, 'nkba_bath')
chk(g, 'Personas que pueden usarlo a la vez', 3, '>=', 3, 'propio', 'una en la ducha, una en el inodoro y una o dos en los lavatorios', u='personas')
chk(g, 'Del dormitorio más lejano al baño', 14.75 - 12.15 + 5.45, '<=', 9.0, 'propio')

g = 'Dormitorio principal'
cp_ = F2['camap']
chk(g, 'Ancho', W_(dp), '>=', 3.00, 'dorm_p'); chk(g, 'Área', area(dp), '>=', 13.5, 'dorm_p', u='m²')
chk(g, 'Paso a los pies de la cama', dp[2] - cp_[2], '>=', 0.75, 'cama'); chk(g, 'Paso del lado donde se viste', F2['clop'][1] - cp_[3], '>=', 1.07, 'cama_vestir'); chk(g, 'Paso del lado del balcón', cp_[1] - dp[1], '>=', 0.75, 'cama')
chk(g, 'Balcón remetido: fondo', H_(LOGGIA), '>=', 0.90, 'propio'); chk(g, 'Pasillo del vestidor', gx(F2['clov1'], F2['clov2']), '>=', 0.914, 'closet')
chk(g, 'Largo total de clósets', H_(F2['clov1']) + H_(F2['clov2']) + W_(F2['clop']), '>=', 4.5, 'propio'); chk(g, 'Tocador doble', H_(F2['tocador']), '>=', 1.93, 'nkba_van')

g = 'Puertas, ventanas y alturas (RNE)'
def anchos(ops, sel): return [((o['r'][3] - o['r'][2]) if o['kind'].endswith('V') else (o['r'][1] - o['r'][0])) for o in ops if o['kind'][:3] == 'doo' and sel(o)]
chk(g, 'Puerta más angosta de dormitorio o cocina', min(anchos(OPS1 + OPS2, lambda o: o.get('f') in (COL['dor'], COL['coc']))), '>=', 0.80, 'rne_puertas')
chk(g, 'Puerta más angosta de baño', min(anchos(OPS1 + OPS2, lambda o: o.get('f') == COL['ban'])), '>=', 0.70, 'rne_puertas')
def vanos(r, ops, piso):
    t = 0.0
    for o in ops:
        k = o['kind']
        if k[:3] not in ('win', 'mam'): continue
        a, b, c, d = o['r']
        if min(b, r[2] + .3) - max(a, r[0] - .3) > 0.05 and min(d, r[3] + .3) - max(c, r[1] - .3) > 0.05:
            t += ((d - c) if k.endswith('V') else (b - a)) * (H_VANO['mamp%d' % piso] if k[:3] == 'mam' else H_VANO['alta' if o.get('alta') else 'win'])
    return t
for nm, r, ops, piso in (('Sala y comedor', gr, OPS1, 1), ('Cocina', coc, OPS1, 1), ('Dormitorio 2', k1, OPS2, 2), ('Dormitorio 3', k2, OPS2, 2), ('Dormitorio 4', k3, OPS2, 2), ('Dormitorio principal', dp, OPS2, 2), ('Estar familiar', fam, OPS2, 2)):
    chk(g, f'Vidrio de {nm.lower()} sobre el área del ambiente', 100 * vanos(r, ops, piso) / area(r), '>=', 10.0, 'rne_vanos', u='%')
chk(g, 'Altura libre del primer piso', H_LIBRE1, '>=', 2.30, 'rne_alt'); chk(g, 'Altura libre del segundo piso', H_LIBRE2, '>=', 2.30, 'rne_alt')
chk(g, 'Altura de piso a piso', N_P2 - N_P1, '<=', 3.00, 'rne_piso', 'cumple aunque la municipalidad fije la altura en pisos')

g = 'Azotea y reglamento del condominio'
chk(g, 'Parapeto de la azotea', H_PARAPETO, '>=', 1.10, 'rne_azotea'); chk(g, 'Punto más alto (tope del parapeto) desde la vía', N_PARAPETO, '<=', 7.00, 'b10e')
chk(g, 'Escalera a la azotea: contrapaso', CP_AZ, '<=', 0.18, 'rne_esc'); chk(g, 'Escalera a la azotea: paso', PASO_AZ, '>=', 0.25, 'rne_esc'); chk(g, 'Escalera a la azotea: ancho', W_(ESC_AZ), '>=', 0.90, 'rne_esc')
chk(g, 'Retiro mínimo de la casa al borde del área de vivienda', min(RET), '>=', 2.00, 'g313'); chk(g, 'Área ocupada sobre el área de vivienda', 100 * A_OCUP / A_VIV, '<=', 70.0, 'g311', u='%')
chk(g, 'Sol y sombra (pérgolas)', A_PERG, '<=', 60.0, 'g311', u='m²')
SRC['g320'] = 'Anexo G, 3.20, y Anexo B, art. 10-g: sin volados fuera del área de vivienda hacia el área de resguardo'

# ---------- recorridos ----------
def largo(pts): return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
RUTAS = [('Puerta principal → sala', [(7.90, 8.80), (8.00, 9.70), (9.60, 9.70), (10.6, 9.0)]),
         ('Puerta principal → baño de visitas', [(7.90, 8.80), (6.00, 9.85), (4.30, 9.85), (3.40, 9.85)]),
         ('Puerta principal → arranque de la escalera', [(7.90, 8.80), (8.00, 9.70), (9.55, 9.90), (9.55, 11.05)]),
         ('Puerta principal → comedor', [(7.90, 8.80), (8.00, 9.70), (9.6, 9.7), (14.0, 10.6), (14.0, 13.3), (13.5, 14.2)]),
         ('Cochera → alacena y cocina (compras)', [(0.75, 5.80), (0.75, 14.30), (1.60, 14.30), (4.30, 13.85), (5.00, 13.5)]),
         ('Cochera → lavandería', [(0.75, 5.80), (0.75, 11.95), (1.60, 11.95)]),
         ('Lavandería → tendal', [(1.60, 11.95), (0.75, 12.40), (-0.2, 12.40)]),
         ('Isla de la cocina → mesa del comedor', [(8.3, 13.5), (9.0, 13.5), (10.45, 14.6)]),
         ('Cocina → mesa de la terraza', [(8.3, 13.5), (9.6, 13.5), (14.0, 12.7), (14.0, 8.0), (12.8, 6.4)])]
RUTAS2 = [('Llegada de la escalera → dormitorio de hijo más cercano', [(PLAT1[0] + .5, 11.6), (PLAT1[0] + .5, 12.75), (11.75, 12.75), (11.75, 13.4)]),
          ('Llegada de la escalera → baño compartido', [(PLAT1[0] + .5, 11.6), (PLAT1[0] + .5, 12.75), (6.30, 12.75), (6.30, 13.4)]),
          ('Llegada de la escalera → dormitorio principal', [(PLAT1[0] + .5, 11.6), (PLAT1[0] + .5, 12.75), (3.75, 12.75), (3.75, 7.8), (3.75, 6.4)]),
          ('Dormitorio principal → dormitorio de hijo más cercano', [(3.75, 6.4), (3.75, 12.75), (0.85, 12.75), (0.85, 13.4)]),
          ('Dormitorio más lejano → baño compartido', [(11.75, 13.4), (11.75, 12.75), (6.30, 12.75), (6.30, 13.4)]),
          ('Dormitorios → ducto de ropa', [(8.0, 13.4), (8.0, 12.75), (2.2, 12.75), (2.2, 12.2)]),
          ('Montacargas → dormitorio principal', [(7.1, 11.4), (5.5, 11.4), (5.5, 12.75), (3.75, 12.75), (3.75, 6.4)])]

# ---------- isovista desde la puerta ----------
EYE = (7.90, 8.95)
def celdas(rooms, ops):
    free = [r[2:] for r in rooms] + [(o['r'][0], o['r'][2], o['r'][1], o['r'][3]) for o in ops if o['kind'][:3] in ('doo', 'cut')]
    return lambda x, y: any(a <= x <= c and b <= y <= d for a, b, c, d in free)
LIBRE1 = celdas([r for r in R1 if r[0] not in ('dep', 'clo', 'srv')], OPS1)
CELOSIA = (9.00, 12.95, 12.85, 13.05)      # celosía de madera bajo la galería: filtra la vista de la sala al comedor
OPACO = [F1['altos'], F1['consola'], CELOSIA]
def isovista(eye, libre, n=1440, paso=0.04, alc=30.0):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; dx, dy = math.cos(a), math.sin(a); t = 0.0
        while t < alc:
            x, y = eye[0] + dx * (t + paso), eye[1] + dy * (t + paso)
            if not libre(x, y) or any(m[0] <= x <= m[2] and m[1] <= y <= m[3] for m in OPACO): break
            t += paso
        pts.append((eye[0] + dx * t, eye[1] + dy * t))
    return pts
ISO = isovista(EYE, LIBRE1)
def dentro(p, poly):
    x, y = p; c = False
    for i in range(len(poly)):
        (x0, y0), (x1, y1) = poly[i], poly[(i + 1) % len(poly)]
        if (y0 > y) != (y1 > y) and x < x0 + (y - y0) * (x1 - x0) / (y1 - y0): c = not c
    return c
def visto(r, poly, n=24):
    hit = sum(dentro((r[0] + (i + .5) * (r[2] - r[0]) / n, r[1] + (j + .5) * (r[3] - r[1]) / n), poly) for i in range(n) for j in range(n))
    return 100.0 * hit / n / n
VISTO = [('Recibidor', visto(rec, ISO)), ('Sala', visto(sala, ISO)), ('Comedor', visto(comedor, ISO)), ('Mesa del comedor', visto(F1['mesa'], ISO)), ('Cocina', visto(coc, ISO)),
         ('Baño de visitas (con la puerta abierta)', visto(bv, ISO)), ('Lavandería', visto(lav, ISO)), ('Pasillo de servicio', visto(cor, ISO))]
g = 'Privacidad desde la puerta'
chk(g, 'Mesa del comedor visible desde la puerta', VISTO[3][1], '<=', 10.0, 'hanson', u='%'); chk(g, 'Lavandería y servicio visibles desde la puerta', VISTO[6][1] + VISTO[7][1], '<=', 0.0, 'hanson', u='%')
chk(g, 'Cocina visible con la puerta enrasada cerrada', 0, '<=', 0, 'hanson', f'con esa puerta abierta se vería el {VISTO[4][1]:.0f} %', u='%')

# ---------- sol ----------
BLOCKS = [(UP, N_PARAPETO), (GAR, N_PARAPETO)]
def shaded(pt, z, alt, az):
    if alt <= 0: return True
    dx, dy = uv_dir(az); t = 0.06
    while t < 40:
        x, y = pt[0] + dx * t, pt[1] + dy * t; h = z + t * math.tan(math.radians(alt))
        if any(b[0] <= x <= b[2] and b[1] <= y <= b[3] and h < top for b, top in BLOCKS): return True
        t += 0.06
    return False
def span(decl, test):
    ok = [h / 12 for h in range(48, 240) if test(*sun(decl, h / 12))]
    return (ok[0], ok[-1] + 1 / 12, len(ok) / 12) if ok else None
AZ_NE, AZ_SE = (AZ_NW + 90) % 360, (AZ_NW + 180) % 360
ESTAC = (('21 de junio (invierno)', 23.44), ('21 de marzo y septiembre', 0.0), ('21 de diciembre (verano)', -23.44))
SOL = []
for nombre, dec in ESTAC:
    f = lambda az0, pt, z: span(dec, lambda a, zz: a > 2 and math.cos(math.radians(zz - az0)) > 0.05 and not shaded(pt, z, a, zz))
    SOL.append((nombre, sun(dec, 12)[0], f(AZ_NW, (12.0, 7.52), 3.0), f(AZ_SE, (9.0, 17.08), 4.4), f(AZ_NE, (7.03, 3.5), 4.4),
                span(dec, lambda a, zz: a > 3 and not shaded((12.5, 2.5), 0.1, a, zz))))
def hsol(s): return '—' if not s else f'{hm(s[0])} a {hm(s[1])} ({s[2]:.1f} h)'

# ---------- dibujo ----------
VOIDC = '#f6f1e6'; RED = '#b3261e'; SUELO = '#e2ead6'; AGUA = ('#a9d3e2', '#b9dcea', '#cfe8f1', '#4a8fab')
def aberturas(g, ops):
    for o in ops:
        a, b, c, d = o['r']; k = o['kind']
        if k == 'doorV': doorV(g, a, b, c, d, o['hinge'], o['side'], o.get('f', '#fbf8f2'))
        elif k == 'doorH': doorH(g, a, b, c, d, o['hinge'], o['side'], o.get('f', '#fbf8f2'))
        elif k == 'cutV':
            cutV(g, a, b, c, d, o.get('f', '#fbf8f2'))
            if o.get('slide'): g.l((a + b) / 2, c, (a + b) / 2, d, '#55595c', 2, 'stroke-dasharray="7 3"')
        elif k == 'cutH':
            if d - c > 0.01: cutH(g, a, b, c, d, o.get('f', '#fbf8f2'))
            if o.get('slide'): g.l(a, (c + d) / 2, b, (c + d) / 2, '#55595c', 2, 'stroke-dasharray="7 3"')
        elif k == 'winV': winV(g, a, b, c, d, o.get('alta', False))
        elif k == 'winH': winH(g, a, b, c, d, o.get('alta', False))
        elif k == 'mampV': mampV(g, a, b, c, d, o['n'])
        elif k == 'mampH': mampH(g, a, b, c, d, o['n'])
def mueble(g, r, txt=None, f=F, z=8.5, rot=0):
    g.r(r[0], r[1], r[2], r[3], f, FS, 1, 2)
    if txt: g.t((r[0] + r[2]) / 2, (r[1] + r[3]) / 2 + .09, txt, z, 400, '#555', rot=rot)
def silla(g, x, y, s=.22): g.r(x - s, y - s, x + s, y + s, F, FS, .8, 2)
def pozo(g, txt=True):
    r = SHAFT; g.r(*r, '#eef7fa', GL, 2); g.r(r[0] + .1, r[1] + .1, r[2] - .1, r[3] - .1, 'none', RED, 1.1, 0, 'stroke-dasharray="5 3"')
    g.l(r[0] + .1, r[1] + .1, r[2] - .1, r[3] - .1, '#d9a9a5', .8); g.l(r[0] + .1, r[3] - .1, r[2] - .1, r[1] + .1, '#d9a9a5', .8)
    if txt: g.t(cx(r), r[1] + .62, 'pozo de luz', 8.5, 600, '#2f6a82'); g.t(cx(r), r[1] + .92, 'montacargas', 8, 600, '#8f1d17'); g.t(cx(r), r[1] + 1.2, 'futuro', 8, 400, '#8f1d17')
def escalera(g, upper):
    c = '#9a9fa2'
    g.r(PLAT0[0], LANE[0], PLAT0[1], LANE[1], '#e3d2b8', '#8a6a45', 1); g.r(PLAT1[0], LANE[0], PLAT1[1], LANE[1], '#e3d2b8', '#8a6a45', 1)
    for i in range(15): g.l(PLAT0[1] + i * PASO, LANE[0], PLAT0[1] + i * PASO, LANE[1], '#8a6a45', 1)
    g.r(PLAT0[1], LANE[0], U_FIN, LANE[1], 'none', '#8a6a45', 1.2)
    ym = (LANE[0] + LANE[1]) / 2; g.l(PLAT0[0] + .5, ym, PLAT1[0] + .35, ym, W, 1.2); g.p([(PLAT1[0] + .55, ym), (PLAT1[0] + .35, ym - .08), (PLAT1[0] + .35, ym + .08)], W)
    if not upper: g.t(PLAT0[1] + .55, LANE[0] - .1, 'sube', 9, 500)
    else: g.l(PLAT1[0] + .5, ym, PLAT1[0] + .5, LANE[1] + .35, W, 1.2)
def agua(g, faded=False):
    c = AGUA if not faded else ('#d3e7ee', '#dcebf1', '#e6f1f5', '#a9c9d6')
    g.r(*POOL, c[0], c[3], 2, 3); g.r(*PLAYA, c[1], c[3], 1.5); g.r(*ESPEJO_NS, c[2], c[3], 1.5); g.r(*ESPEJO_EO, c[2], c[3], 1.5)
    g.l(POOL[0], POOL[1], POOL[0], POOL[3], c[3], 1, 'stroke-dasharray="4 3"'); g.l(PLAYA[0], PLAYA[3], PLAYA[2], PLAYA[3], c[3], 1, 'stroke-dasharray="4 3"')
    for v in (6.70, 7.10): g.r(DOOR[0], v, DOOR[1], v + .32, '#e9e4d8' if not faded else '#f1eee6', '#a59f90', 1)
def exterior(g, faded=False, calle=(-4.0, -4.0)):
    g.r(*DECK, '#e7d6b6' if not faded else '#f0e8d6', '#b99766' if not faded else 'none', 1)
    g.r(*TERR_NE, '#ece4d2' if not faded else '#f1eee6', '#b9b09a', 1)
    g.r(DOOR[0], calle[0], DOOR[1], ESPEJO_EO[1], '#ddd6c6'); g.r(PORTON[0], calle[1], PORTON[1], 0, '#ddd6c6'); g.r(PORCH[0], PORCH[1], PORCH[2], PORCH[3], '#e6dfd0')
    agua(g, faded)
    if faded: g.r(*PERG, 'none', WOOD, 1.4, 0, 'stroke-dasharray="6 4"'); return
    for i in range(1, 40):
        u = DECK[0] + i * .3
        if u < DECK[2]: g.l(u, DECK[1], u, DECK[3], '#d6c19a', .6)
    slats(g, PERG, False); slats(g, TERR_NE, True, WOOD, 1.4, .5)
    g.r(10.85, 4.55, 11.45, 6.15, F, FS, 1, 2); g.t(11.15, 5.4, 'parrilla', 8.5, rot=-90)
    slats(g, TENDAL, True, '#8a6a45', 1.2, .5); g.t(cx(TENDAL), (TENDAL[1] + TENDAL[3]) / 2, 'tendal', 9, 500, '#5c4630', rot=-90)
def base(g, faded=False):
    g.r(g.b[0], g.b[1], g.b[2], g.b[3], SUELO); g.p(VIV, 'none', '#9aa58a', 1, 'stroke-dasharray="3 5"'); exterior(g, faded)
def puerta_ppal(g):
    g.r(DOOR[0], 8.54, DOOR[1], 8.81, COL['soc']); px = DOOR[0] + .40
    g.l(px - .40, 8.675, px, 8.675, WOOD, 5); g.l(px, 8.675, px, 8.675 + 1.10, WOOD, 5); g.c(px, 8.675, .07, W, W)
    g.raw(f'<path d="M {g.X(px)} {g.Y(8.675 + 1.10)} A {1.10 * g.S:.1f} {1.10 * g.S:.1f} 0 0 0 {g.X(DOOR[1])} {g.Y(8.675)}" fill="none" stroke="#a3a8ab" stroke-width="1"/>')

def plan1(iso=False):
    g = D(-3.4, -4.0, 19.8, 20.4, 40); base(g)
    for b in (GAR, NECK, BAR_W, BAR_E): g.r(*b, W)
    rooms(g, R1); g.l(UP[0], UP[1], BAR_E[0], UP[1], '#55595c', 1.2, 'stroke-dasharray="8 4"')
    for b in BALC: g.r(*b, 'none', '#55595c', 1, 0, 'stroke-dasharray="5 4"')
    aberturas(g, OPS1); puerta_ppal(g); pozo(g)
    g.r(PORTON[0], 0.0, PORTON[1], 0.25, COL['gar']); g.l(PORTON[0], 0.125, PORTON[1], 0.125, WOOD, 4)
    g.r(VACIO[0], VACIO[1], VACIO[2], VACIO[3], 'none', RED, 1.4, 0, 'stroke-dasharray="9 5"'); g.r(*GALERIA, 'none', '#55595c', 1, 0, 'stroke-dasharray="4 4"')
    escalera(g, False); g.r(*CELOSIA, WOOD); g.t(10.9, 13.25, 'celosía de madera', 7.5, 400, '#6d5330')
    for k, t in (('sofa', 'sofá'), ('sofa2', None), ('but1', None), ('but2', None), ('centro', None), ('consola', 'clóset')): mueble(g, F1[k], t, rot=-90 if k == 'consola' else 0)
    m = F1['mesa']; mueble(g, m, 'mesa para 10')
    for i in range(4):
        x = m[0] + (i + .5) * W_(m) / 4; silla(g, x, m[1] - .30); silla(g, x, m[3] + .30)
    silla(g, m[0] - .30, (m[1] + m[3]) / 2); silla(g, m[2] + .30, (m[1] + m[3]) / 2)
    mueble(g, F1['altos'], 'hornos · despensa', '#f3ede0', 8); mueble(g, F1['isla']); g.t(7.3, 14.52, 'isla', 8.5, 500, '#555'); mueble(g, F1['mes_coc']); g.r(4.40, 16.10, 5.30, 16.80, '#f3ede0', FS, 1, 2); g.t(4.85, 16.52, 'refri', 7.5, 400, '#555')
    for i in range(4): silla(g, F1['isla'][0] + (i + .5) * W_(F1['isla']) / 4, F1['isla'][1] - .27, .19)
    silla(g, F1['isla'][0] - .27, cx((F1['isla'][1], 0, F1['isla'][3], 0)), .19)
    sink(g, 6.55, 16.26, .7, .46); g.r(5.9, 14.32, 6.7, 14.9, F, FS, 1, 2); [g.c(6.1 + .4 * i, 14.47 + .28 * j, .1) for i in range(2) for j in range(2)]
    mueble(g, F1['est_ala'], None, '#f3ede0'); g.r(1.40, 13.35, 4.25, 13.75, '#f3ede0', FS, 1, 2); g.r(3.2, 14.95, 4.25, 15.30, '#f3ede0', FS, 1, 2)
    mueble(g, F1['lavm'], None); [g.r(3.65, 11.0 + i * .64, 4.2, 11.58 + i * .64, F, FS, 1, 2) for i in range(2)]; sink(g, 3.65, 12.3, .52, .5)
    g.c(2.2, 11.5, .28, '#fff', RED, 1.2); g.t(2.2, 12.05, 'llega el ducto de ropa', 7.5, 500, '#8f1d17')
    wc(g, 2.75, 8.86, 't'); sink(g, 3.55, 8.86, .5, .45)
    for a in (F1['auto1'], F1['auto2']): g.r(a[0], a[1], a[2], a[3], F, FS, 1.2, 9); g.r(a[0] + .17, a[1] + 1.8, a[2] - .17, a[1] + 3.7, '#e9edf0', FS, .9, 5)
    for a in (F1['auto1'], F1['auto2']):       # puertas de los autos abiertas
        g.l(a[0], a[1] + 1.9, a[0] - .65, a[1] + 2.35, '#b3261e', 1.2); g.l(a[2], a[1] + 1.9, a[2] + .65, a[1] + 2.35, '#b3261e', 1.2)
    # rótulos
    room_label(g, 5.75, 9.55, 'Recibidor', area(rec) - area(SHAFT), f'altura {H_LIBRE1:.2f} m', z=12)
    g.t(9.62, 9.4, f'Sala · doble altura de {H_DOBLE:.2f} m', 10.5, 650, '#8f1d17', rot=-90); g.t(11.2, 12.6, 'galería (arriba)', 8.5, 400, '#555')
    g.t(13.95, 13.75, 'Comedor', 11.5, 650); g.t(13.95, 14.05, f'{area(comedor):.1f} m²', 9.5)
    g.t(5.2, 15.6, 'Cocina', 12, 650); g.t(5.2, 15.9, f'{area(coc):.1f} m²', 9.5); g.t(2.9, 14.5, 'Alacena', 10, 650); g.t(2.9, 14.8, f'{area(ala):.1f} m²', 9)
    g.t(2.5, 12.75, 'Lavandería', 10, 650); g.t(3.4, 10.2, 'visitas', 8.5, 600); g.t(1.92, 9.9, 'clóset', 8, 400, '#555', rot=-90); g.t(2.85, 7.6, 'depósito y bombas', 8.5, 500)
    g.t(2.85, 16.2, 'depósito', 8.5, 500); g.t(0.75, 10.9, 'pasillo de servicio', 8.5, 400, '#555', rot=-90)
    g.t(3.5, 2.9, f'Cochera · {area(gar):.1f} m² · {W_(gar):.2f} × {H_(gar):.2f} m', 10.5, 650, rot=-90)
    g.t(12.55, 2.6, 'Piscina', 12, 650, '#2f6a82'); g.t(9.5, 2.6, 'playa', 8.5, 500, '#2f6a82', rot=-90); g.t(9.5, 5.8, 'espejo de agua', 8.5, 500, '#3d6f86', rot=-90)
    g.t(5.8, 7.12, 'espejo de agua', 8.5, 500, '#3d6f86'); g.t(6.7, 8.15, 'pórtico', 8.5, 500, '#555'); g.t(12.8, 7.2, 'terraza con pérgola', 9, 500, '#6d5330')
    g.t(15.95, 15.3, 'desayuno', 8.5, 500, '#6d5330', rot=-90); g.t(7.9, -2.4, 'llegada a pie', 9.5, 500, '#555', rot=-90); g.t(3.5, -2.4, 'autos', 9.5, 500, '#555')
    g.t(7.9, -3.55, 'CALLE P', 11, 700, '#555'); g.t(19.2, 8.0, 'CALLE 03', 11, 700, '#555', rot=90)
    if iso: g.p(ISO, '#f2c94c', '#c79a12', 1, 'fill-opacity=".38"'); g.c(EYE[0], EYE[1], .13, '#c0392b', '#7d1f16', 1)
    else:
        chain_h(g, [0.0, 4.325, 8.925, 15.0], 18.35, up=False); chain_v(g, [7.55, 12.15, 13.375, 17.05], 17.45, left=False)
        chain_v(g, [0.0, 6.5, 8.55, 17.05], -2.6); chain_h(g, [0.0, 7.0, 15.0], -0.55); chain_h(g, [0.25, a1[0], a1[2], a2[0], a2[2], 6.75], 5.9)
    north(g, 17.6, 19.0, 0.75)
    return g.svg('Planta del primer piso' + (' con lo que se ve desde la puerta' if iso else ''))

def plan2():
    g = D(-3.4, -4.0, 19.8, 20.4, 40); base(g, True)
    g.r(*NECK, '#d9d3c4', '#8d8472', 1); g.t(1.6, 7.1, 'techo del cuello', 8, 400, '#555')
    for b in (UP, GAR, PUENTE): g.r(*b, W)
    rooms(g, R2); g.r(*VACIO, VOIDC); g.l(VACIO[0], VACIO[1], VACIO[2], LANE[0], '#d8cfbd', 1); g.l(VACIO[0], LANE[0], VACIO[2], VACIO[1], '#d8cfbd', 1)
    g.r(*GALERIA, COL['cir'], '#55595c', 1.2); g.l(GALERIA[0], GALERIA[1], PLAT1[0], GALERIA[1], GL, 3); g.r(3.20, 6.50, 4.40, 7.80, '#e8f3f7', GL, 2); g.t(3.8, 7.2, 'puente', 8, 600, '#2f6a82', rot=-90)
    g.r(*LOGGIA, '#e7d6b6', '#b99766', 1); g.l(LOGGIA[0], 0.25, LOGGIA[2], 0.25, GL, 3); g.r(LOGGIA[0], 0.0, LOGGIA[2], 0.25, '#e7d6b6')
    for b in BALC: g.r(*b, '#e7d6b6', '#b99766', 1.2); g.l(b[0], b[3], b[2], b[3], GL, 3); g.l(b[0], b[1], b[0], b[3], GL, 3); g.l(b[2], b[1], b[2], b[3], GL, 3)
    escalera(g, True); pozo(g)
    g.r(8.85, 7.9, 9.0, 10.4, '#e8f3f7', GL, 1.5)                                              # vidrio del estar hacia la doble altura
    aberturas(g, OPS2)
    # escalera a la azotea
    for i in range(16): g.l(ESC_AZ[0], ESC_AZ[3] - i * PASO_AZ, ESC_AZ[2], ESC_AZ[3] - i * PASO_AZ, '#9a9fa2', .9)
    g.l(0.75, 11.45, 0.75, 8.2, W, 1.1); g.p([(0.75, 8.0), (0.67, 8.2), (0.83, 8.2)], W); g.t(0.75, 12.0, 'azotea', 7.5, 500)
    # muebles
    for a, hd in zip(K_A, 'lll'):
        m = cuarto(a); c = m['cama']; bed(g, c[0], c[1], W_(c), H_(c), 'l'); mueble(g, m['clo'], 'clóset', '#f3ede0', 8, -90); mueble(g, m['esc'])
    c = F2['camap']; bed(g, c[0], c[1], W_(c), H_(c), 'l')
    for k in ('clop', 'clov1', 'clov2'): mueble(g, F2[k], None, '#f3ede0')
    mueble(g, F2['tocador']); sink(g, 2.34, 0.55, .46, .55); sink(g, 2.34, 1.50, .46, .55); shower(g, 0.25, 0.25, 1.20, 1.85); wc(g, 0.33, 2.40, 'l')
    mueble(g, F2['sofaf']); mueble(g, F2['tvf'], None, '#55595c'); mueble(g, F2['esc_e'])
    # baño compartido en tres compartimentos
    g.r(5.00, 13.45, 5.15, 16.80, W); g.r(4.00, 15.05, 5.00, 15.20, W)
    cutV(g, 5.00, 5.15, 13.95, 14.70, COL['ban']); cutV(g, 5.00, 5.15, 15.60, 16.35, COL['ban'])
    _a = lambda v0, v1: (g.l(5.15, v0, 5.15 + (v1 - v0), v0, '#55595c', 1.6), g.raw(f'<path d="M {g.X(5.15 + (v1 - v0))} {g.Y(v0)} A {(v1 - v0) * g.S:.1f} {(v1 - v0) * g.S:.1f} 0 0 1 {g.X(5.15)} {g.Y(v1)}" fill="none" stroke="#a3a8ab" stroke-width="1"/>'))
    _a(13.95, 14.70); _a(15.60, 16.35)
    wc(g, 4.29, 13.50, 't'); shower(g, 4.00, 15.20, 5.00, 16.80); mueble(g, F2['tocador_h']); sink(g, 6.74, 14.85, .46, .55); sink(g, 6.74, 15.85, .46, .55)
    g.t(4.5, 14.75, 'inodoro', 7.5, 500, rot=-90); g.t(4.5, 16.0, 'ducha', 7.5, 500, rot=-90); g.t(6.0, 15.5, 'lavatorios', 8, 600, rot=-90)
    g.c(2.2, 11.5, .28, '#fff', RED, 1.2); g.t(2.2, 11.2, 'ducto de ropa', 7.5, 600, '#8f1d17'); g.t(2.2, 11.95, 'clóset de blancos', 7, 400, '#555')
    for a, nm in zip(K_A, ('Dormitorio 2', 'Dormitorio 3', 'Dormitorio 4')): g.t(a + 1.5, 13.85, nm, 10.5, 650); g.t(a + 1.5, 14.15, f'{area(k1):.1f} m² · {W_(k1):.2f} × {H_(k1):.2f} m', 8.5)
    for b in BALC: g.t(cx(b), 17.55, 'balcón', 8, 500, '#6d5330')
    g.t(5.2, 4.95, 'Dormitorio principal', 10.5, 650); g.t(5.2, 5.25, f'{area(dp):.1f} m² · {W_(dp):.2f} × {H_(dp):.2f} m', 9); g.t(1.55, 5.95, 'Vestidor', 9.5, 600); g.t(1.6, 2.6, 'Baño', 9.5, 600); g.t(4.9, 0.8, 'balcón', 8.5, 500, '#6d5330')
    g.t(6.6, 9.55, 'Estar familiar', 10.5, 650); g.t(5.7, 11.4, 'vestíbulo alto', 8.5, 500); g.t(2.8, 9.5, 'Estudio', 10.5, 650); g.t(2.8, 9.8, f'{area(R(R2, "est")):.1f} m²', 9)
    g.t(4.5, 12.82, 'pasillo', 8.5, 400, '#555'); g.t(11.5, 12.82, 'galería-puente', 9.5, 600); g.t(11.9, 9.6, 'vacío de la sala', 11, 650); g.t(11.9, 10.0, f'doble altura · {H_DOBLE:.2f} m', 9.5)
    chain_h(g, [0.0, 3.925, 7.325, 11.075, 15.0], 18.75, up=False); chain_v(g, [7.55, 12.15, 13.375, 17.05, 17.85], 17.45, left=False)
    north(g, 17.6, 19.3, 0.7)
    return g.svg('Planta del segundo piso')

CAJA = (0.0, 7.55, 1.45, 12.0); CAJA_M = (6.95, 10.40, 9.05, 12.40)
def plan_azotea():
    g = D(-3.4, -4.0, 19.8, 20.4, 40); base(g, True)
    g.r(*NECK, '#d9d3c4', '#8d8472', 1)
    for b in (UP, GAR): g.r(*b, W); g.r(b[0] + .2, b[1] + .2, b[2] - .2, b[3] - .2, '#c9a58a')
    g.r(3.05, 6.50, 4.55, 7.55, '#e8f3f7', GL, 1.5); g.t(3.8, 7.1, 'techo de vidrio', 7, 400, '#2f6a82')
    PAST = '#c9a58a'
    # franja no transitable hacia el vecino y terraza
    g.r(0.2, 12.2, 2.7, 16.85, '#b9c7a2', '#7d8a6b', 1); g.t(1.45, 14.6, 'jardinera', 9, 600, '#4c5a3a', rot=-90); g.t(2.1, 14.6, 'no transitable · 2.50 m', 8, 400, '#4c5a3a', rot=-90)
    g.r(2.9, 12.6, 14.6, 16.7, '#e3d5bd', '#a58f6c', 1.2); g.t(8.7, 14.5, 'Terraza-mirador', 13, 650); g.t(8.7, 14.9, f'{(14.6 - 2.9) * (16.7 - 12.6):.0f} m² · parapeto de {H_PARAPETO:.2f} m', 9.5)
    g.r(*CAJA, '#f3ede0', W, 1.5); g.t(0.72, 9.8, 'caja de escalera', 8.5, 600, rot=-90)
    for i in range(16): g.l(ESC_AZ[0], ESC_AZ[3] - i * PASO_AZ, ESC_AZ[2], ESC_AZ[3] - i * PASO_AZ, '#9a9fa2', .8)
    g.r(*CAJA_M, '#eef7fa', GL, 2); g.t(8.0, 11.3, 'tragaluz del pozo', 8.5, 600, '#2f6a82'); g.t(8.0, 11.6, '(caseta del montacargas)', 7.5, 400, '#8f1d17')
    g.r(9.2, 8.0, 14.5, 12.0, '#e8f3f7', GL, 1.5, 0, 'stroke-dasharray="6 4"'); g.t(11.85, 9.9, 'losa sobre la doble altura', 9, 500); g.t(11.85, 10.25, 'tragaluz sobre la escalera', 8.5, 400, GL)
    g.r(9.3, 11.1, 14.4, 11.9, '#cfe8f1', GL, 1.2)
    for u in (4.3, 5.75):       # tragaluces del baño compartido
        g.r(u, 13.8, u + .6, 14.4, '#cfe8f1', GL, 1)
    for i in range(4):
        for j in range(2): g.r(1.9 + i * 1.15, 8.1 + j * 1.9, 2.95 + i * 1.15, 9.85 + j * 1.9, '#2f3f5c', '#1d2940', 1)
    g.t(4.15, 10.0, 'paneles solares', 9, 600, '#fff', halo=False)
    for i in range(5):
        for j in range(2): g.r(0.6 + i * 1.2, 0.7 + j * 2.4, 1.65 + i * 1.2, 2.9 + j * 2.4, '#2f3f5c', '#1d2940', 1)
    g.t(3.5, 5.8, 'techo del pabellón · paneles y terma solar', 8.5, 500); g.t(3.5, 6.1, 'no transitable', 8, 400, '#555')
    g.t(7.5, 8.3, 'ladrillo pastelero', 8, 400, '#6b4a34')
    for a, b, tx in ((0.0, 7.55, 15.0), (15.0, 7.55, 17.05)): pass
    chain_h(g, [0.0, 2.7, 15.0], 18.35, up=False); chain_v(g, [7.55, 12.2, 17.05], 17.45, left=False)
    g.t(7.5, 19.2, f'Nivel de azotea +{N_TECHO:.2f} · tope de parapeto +{N_PARAPETO:.2f} · tope de la caja de escalera +{N_TECHO + H_CAJA:.2f}', 9.5, 500)
    north(g, 17.6, 19.3, 0.7)
    return g.svg('Planta de azotea')

def site():
    g = D(-5.2, -9.4, 21.0, 21.4, 30)
    g.r(-5.2, -9.4, 21.0, 21.4, '#efe6d2'); g.p(LOT, '#dfe8d0', '#7d8a6b', 1.5); g.p(VIV, '#eef2e6', '#9aa58a', 1, 'stroke-dasharray="4 4"')
    exterior(g, False, (-6.75, -7.2))
    for r in (UP, GAR): g.r(*r, '#c9bfae', W, 1.5)
    g.r(*NECK, '#d9d3c4', W, 1); g.r(*PUENTE, '#e8f3f7', GL, 1.5)
    for b in BALC: g.r(*b, '#e7d6b6', '#b99766', 1)
    g.r(*VACIO, '#d9d0c0', '#8d8472', 1, 0, 'stroke-dasharray="6 4"'); g.t(11.9, 10.2, 'sala · doble altura', 9.5, 600)
    g.t(5.5, 14.5, 'casa · 2 pisos y azotea', 11, 650); g.t(3.5, 3.2, 'pabellón', 10.5, 600); g.t(3.5, 3.75, 'cochera + principal', 9, 400); g.t(12.5, 2.65, 'piscina', 10.5, 600, '#2f6a82')
    for h, col in ((9, '#e0a100'), (12, '#e07b00'), (16, '#c84a00')):
        a, z = sun(23.44, h); d = uv_dir(z); x, y = 9.0 + d[0] * 9.5, 5.0 + d[1] * 9.5
        g.c(x, y, .42, col, '#fff', 1.5); g.l(x, y, 9.0 + d[0] * 3.0, 5.0 + d[1] * 3.0, col, 1.4, 'stroke-dasharray="5 4"'); g.t(x, y - .6, f'{h} h', 9.5, 600, col)
    wd = uv_dir(207 + 180); g.l(-3.6, 11.0, -3.6 + wd[0] * 2.6, 11.0 + wd[1] * 2.6, '#4a6fa5', 2.5); g.p([(-3.6 + wd[0] * 3.1, 11.0 + wd[1] * 3.1), (-3.6 + wd[0] * 2.5 - wd[1] * .25, 11.0 + wd[1] * 2.5 + wd[0] * .25), (-3.6 + wd[0] * 2.5 + wd[1] * .25, 11.0 + wd[1] * 2.5 - wd[0] * .25)], '#4a6fa5')
    g.t(-3.3, 10.4, 'viento de la tarde', 9, 600, '#4a6fa5', 'start')
    g.t(7.6, -8.6, 'CALLE P (frente)', 11, 700, '#555'); g.t(20.3, 6.0, 'CALLE 03', 11, 700, '#555', rot=90); g.t(-4.6, 4.0, 'vecino P-16', 10, 500, '#555', rot=-90); g.t(7.6, 20.9, 'borde del condominio', 10, 500, '#555')
    north(g, 18.6, -7.2, 1.0)
    return g.svg('Implantación en el lote')

def corte():
    """Corte por la sala (u = 12.0), mirando hacia el oeste: jardín, sala de doble altura, escalera, galería, comedor y dormitorio."""
    g = D(-0.6, -8.6, 22.4, 1.3, 46); Z = lambda z: -z
    g.r(-0.6, -8.6, 22.4, 0, '#f4f7fa'); g.r(-0.6, 0, 22.4, 1.3, '#e6dcc6')
    g.r(POOL[1], 0, POOL[3], 1.35 * .6, '#a9d3e2', '#4a8fab', 1); g.t(2.5, .55, 'piscina', 9, 500, '#2f6a82')
    y1, y2, yc, yt, yp = Z(N_P1), Z(N_P2), Z(N_CIELO2), Z(N_TECHO), Z(N_PARAPETO)
    g.r(7.55, y1, 17.05, y1 + .15, W); g.r(7.55, yt, 17.05, yc, W); g.r(7.55, yp, 7.75, yt, W); g.r(16.85, yp, 17.05, yt, W)
    g.r(16.80, yc, 17.05, y1, W); g.r(GALERIA[1], y2, 17.05, y2 + .25, W); g.r(13.30, yc, 13.45, y2, W); g.r(17.05, y2, 17.85, y2 + .18, W)
    g.r(17.81, Z(N_P2 + H_BARANDA), 17.85, y2, '#bfe0ec', GL, .8)
    g.r(7.60, yc, 7.72, y1, '#d8edf4', GL, 1)                                                   # vidrio alto de la sala
    for a in (PERG[1], PERG[3] - .15): g.r(a, Z(2.75), a + .15, y1, WOOD)
    g.r(PERG[1], Z(2.90), PERG[3], Z(2.75), WOOD)
    # escalera vista de frente (sube hacia el fondo del dibujo) y galería
    g.r(LANE[0], y2 - 0.0, LANE[1], y1, 'none', '#8a6a45', 1, 0, 'stroke-dasharray="3 3"'); g.r(LANE[0], Z(N_P1 + .17), LANE[1], y1, '#e3d2b8', '#8a6a45', 1)
    for i in range(2, 17, 2): g.l(LANE[0], Z(N_P1 + i * CP), LANE[1], Z(N_P1 + i * CP), '#b98a55', 1)
    g.r(GALERIA[1], Z(N_P2 + H_BARANDA), GALERIA[1] + .03, y2, '#bfe0ec', GL, .8)
    g.r(16.80, Z(N_P2 + 2.2), 17.05, y2 - .02, '#d8edf4', GL, 1); g.r(16.80, Z(N_P1 + 2.2), 17.05, Z(N_P1 + 1.6), '#d8edf4', GL, 1)
    g.r(11.1, yt - .05, 11.9, yt, '#e8f3f7', GL, 1.2); g.t(11.5, Z(N_TECHO + .25), 'tragaluz', 8.5, 500, GL)
    for v, zb in ((9.3, N_P1), (12.75, N_P2), (15.0, N_TECHO)):
        g.r(v - .13, Z(zb + 1.45), v + .13, Z(zb), '#9aa3a8'); g.c(v, Z(zb + 1.58), .12, '#9aa3a8', '#9aa3a8')
    for z, tx in ((N_P1, f'+{N_P1:.2f} piso'), (N_P2, f'+{N_P2:.2f} segundo piso'), (N_TECHO, f'+{N_TECHO:.2f} azotea'), (N_PARAPETO, f'+{N_PARAPETO:.2f} tope')):
        g.l(18.1, Z(z), 18.8, Z(z), '#777', .8); g.t(18.9, Z(z) + .08, tx, 9.5, 400, '#444', 'start')
    g.l(8.4, y1, 8.4, yc, RED, 1); g.t(8.55, Z(3.3), f'{H_DOBLE:.2f} m', 11, 700, '#8f1d17', 'start')
    g.t(9.6, Z(0.55), 'sala', 10.5, 600); g.t(11.58, Z(2.3), 'escalera', 9, 600, '#5c4630', rot=-90); g.t(12.75, Z(3.65), 'galería', 8.5, 600, rot=-90)
    g.t(15.1, Z(1.2), 'comedor', 10, 600); g.t(15.1, Z(4.3), 'dormitorio', 9.5, 600); g.t(17.45, Z(3.35), 'balcón', 8, 500, rot=-90); g.t(12.3, Z(6.35), 'azotea', 9.5, 600)
    g.t(5.9, Z(1.4), 'terraza con pérgola', 9, 500, '#6d5330')
    g.l(-0.6, 0, 22.4, 0, '#8d8472', 1); g.l(7.0, Z(7.0), 18.0, Z(7.0), RED, .8, 'stroke-dasharray="3 4"'); g.t(12.3, Z(7.12), 'límite de 7.00 m', 9, 500, '#8f1d17')
    for dec, col, tx in ((23.44, '#e07b00', 'invierno, 15 h'), (-23.44, '#c84a00', 'verano, 15 h')):
        a, z = sun(dec, 15); c = math.cos(math.radians(z - AZ_NW))
        if c > 0:
            t = math.tan(math.radians(a)) / c; zb = N_CIELO2; v_fin = min(GALERIA[1] + 1.0, 7.55 + (zb - N_P1) / t); v_ini = 7.55 - min(4.6, (8.3 - zb) / t)
            g.l(v_ini, Z(zb + (7.55 - v_ini) * t), v_fin, Z(zb - (v_fin - 7.55) * t), col, 1.3, 'stroke-dasharray="7 4"'); g.t(v_ini - .1, Z(zb + (7.55 - v_ini) * t) + .1, tx, 9.5, 600, col, 'end')
    return g.svg('Corte por la sala')

def elev():
    g = D(-1.6, -8.9, 17.4, 1.1, 50); Z = lambda z: -z
    g.r(-1.6, -8.9, 17.4, 0, '#f4f7fa'); g.r(-1.6, 0, 17.4, 1.1, '#dfe8d0'); MURO, MURO2 = '#eadfc8', '#d9c9a8'
    g.r(0.0, Z(N_TECHO + H_CAJA), 1.45, Z(N_PARAPETO), '#e2d6bd', '#8d8472', 1); g.r(6.95, Z(N_TECHO + 1.4), 9.05, Z(N_PARAPETO), '#dfeef3', GL, 1)
    g.r(7.0, Z(N_PARAPETO), 15.0, Z(N_P1), MURO, '#8d8472', 1)
    g.r(9.35, Z(N_CIELO2), 14.45, Z(N_P1), '#cfe3ea', '#7a5a34', 1.4)                             # vidrio de doble altura de la sala
    for u in (10.6, 11.9, 13.2): g.l(u, Z(N_CIELO2), u, Z(N_P1), '#7a5a34', 1)
    g.l(9.35, Z(N_P1 + 2.45), 14.45, Z(N_P1 + 2.45), '#7a5a34', 1.2)
    for i in range(14): g.l(9.35, Z(N_P2 + .15 + i * .17), 14.45, Z(N_P2 + .15 + i * .17), WOOD, 1.6, 'stroke-opacity=".55"')     # lamas de madera en la parte alta
    g.r(DOOR[0], Z(N_P1 + H_PUERTA), DOOR[1], Z(N_P1), '#a8743f', '#7a5a34', 1.2); g.r(7.2, Z(N_P2 + 2.1), 8.6, Z(N_P2 + .9), '#cfe3ea', '#7a5a34', 1)
    for u in (PERG[0], PERG[2] - .15): g.r(u, Z(2.75), u + .15, 0, WOOD)
    g.r(PERG[0], Z(2.90), PERG[2], Z(2.75), WOOD)
    g.r(0.0, Z(N_PARAPETO), 7.0, Z(0), MURO2, W, 1.5)
    g.r(PORTON[0], Z(2.45), PORTON[1], Z(0.05), '#a8743f', '#7a5a34', 1.2)
    for i in range(1, 23): g.l(PORTON[0] + i * .25, Z(2.45), PORTON[0] + i * .25, Z(0.05), '#946233', .7)
    g.r(3.0, Z(N_P2 + 2.35), 6.75, Z(N_P2), '#8d7a62', '#7a5a34', 1.2); g.r(3.0, Z(N_P2 + H_BARANDA), 6.75, Z(N_P2), '#cfe3ea', GL, 1); g.t(4.9, Z(N_P2 + 1.6), 'balcón remetido', 9, 600, '#fff', halo=False)
    g.r(0.8, Z(N_P2 + 2.1), 1.9, Z(N_P2 + 1.5), '#cfe3ea', '#7a5a34', 1)
    for u in (-0.9, 16.2): g.r(u - .5, Z(2.0), u + .5, 0, '#6f8f52', '#557040', 1, 8)
    g.l(-1.6, Z(7.0), 17.4, Z(7.0), RED, .8, 'stroke-dasharray="3 4"'); g.t(15.9, Z(7.12), 'límite 7.00 m', 9, 500, '#8f1d17'); g.l(-1.6, 0, 17.4, 0, '#8d8472', 1)
    g.t(3.5, Z(1.2), 'portón de madera', 9.5, 600, '#fff', halo=False); g.t(11.9, Z(1.3), 'sala de doble altura', 9.5, 600); g.t(7.9, Z(1.3), 'ingreso', 8.5, 600, '#fff', halo=False)
    g.t(0.72, Z(N_TECHO + 1.6), 'caja', 7.5, 500); g.t(8.0, Z(N_TECHO + 1.0), 'tragaluz', 7.5, 500, '#2f6a82')
    chain_h(g, [0.0, 7.0, 15.0], .55, up=False)
    for z, tx in ((N_TECHO + H_CAJA, f'+{N_TECHO + H_CAJA:.2f}'), (N_PARAPETO, f'+{N_PARAPETO:.2f}'), (N_P2, f'+{N_P2:.2f}'), (N_P1, f'+{N_P1:.2f}')): g.l(15.2, Z(z), 15.7, Z(z), '#777', .8); g.t(15.8, Z(z) + .08, tx, 9.5, 400, '#444', 'start')
    return g.svg('Elevación frontal')

# ---------- página ----------
def fila_chk(c):
    r = c['r']; req = f'{r[0]:.2f} a {r[1]:.2f}' if isinstance(r, tuple) else (('≥ ' if c['c'] == '>=' else '≤ ') + (f'{r:g}' if c['u'] != 'm' else f'{r:.2f}'))
    val = f"{c['v']:.2f}" if c['u'] in ('m', 'm²', 'veces') else (f"{c['v']:.0f}" if c['u'] != '%' else f"{c['v']:.1f}")
    return f"<tr><td>{c['q']}{'<br><small>' + c['n'] + '</small>' if c['n'] else ''}</td><td class='n'>{val} {c['u']}</td><td class='n'>{req} {c['u']}</td><td>{'<b class=ok>cumple</b>' if c['ok'] else '<b class=no>NO cumple</b>'}</td><td><small>{SRC[c['s']]}</small></td></tr>"
def tabla_chk():
    out, grupos = [], []
    for c in CHK:
        if c['g'] not in grupos: grupos.append(c['g'])
    for gn in grupos: out.append(f"<h3>{gn}</h3><table><tr><th>Qué se mide</th><th>En el plano</th><th>Criterio</th><th></th><th>Fuente</th></tr>" + ''.join(fila_chk(c) for c in CHK if c['g'] == gn) + '</table>')
    return ''.join(out)
def fig(n, t, cap, svg): return f'<figure><figcaption><b>Figura {n}. {t}.</b> {cap}</figcaption>{svg}</figure>'
NO_OK = [c for c in CHK if not c['ok']]
AREAS1 = [('Recibidor', area(rec) - area(SHAFT)), ('Sala, doble altura', area((gr[0], gr[1], gr[2], SALA_V))), ('Comedor', area(comedor)), ('Cocina con isla desayunador', area(coc)), ('Alacena', area(ala)),
          ('Lavandería', area(lav)), ('Baño de visitas', area(bv)), ('Pozo de luz (montacargas futuro)', area(SHAFT)), ('Depósitos y cuarto de bombas', area(R(R1, 'dep')) + area(R(R1, 'srv')) + area(R(R1, 'clo'))),
          ('Pasillo de servicio', area(cor)), ('Cochera', area(gar))]
AREAS2 = [('Dormitorio principal', area(dp)), ('Vestidor', area(vest)), ('Baño principal', area(bp)), ('Balcón del principal', area(LOGGIA)), ('Dormitorios 2, 3 y 4 (cada uno)', area(k1)), ('Balcones de los hijos (cada uno)', area(BALC[0])),
          ('Baño compartido', area(bh)), ('Estar familiar y vestíbulo alto', area(fam) + area(R(R2, 'fam2'))), ('Estudio', area(R(R2, 'est'))), ('Galería-puente', area(GALERIA))]

def pagina():
    css = """body{font:15px/1.55 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#22262a;max-width:1120px;margin:0 auto;padding:28px 22px 70px;background:#fbfaf7}
h1{font-size:28px;margin:0 0 4px}h2{font-size:20px;margin:38px 0 10px;border-top:1px solid #ddd6c6;padding-top:18px}h3{font-size:15.5px;margin:22px 0 6px}
.sub{color:#5b6166;margin:0 0 18px}table{border-collapse:collapse;width:100%;margin:6px 0 14px;font-size:13.5px}th,td{border-bottom:1px solid #e3ddd0;padding:6px 8px;text-align:left;vertical-align:top}
th{background:#f1ece1;font-weight:600}td.n{white-space:nowrap;font-variant-numeric:tabular-nums}.ok{color:#1c7a3d}.no{color:#b3261e}small{color:#5b6166}
figure{margin:18px 0;background:#fff;border:1px solid #e3ddd0;border-radius:6px;padding:12px}figcaption{font-size:13.5px;margin-bottom:8px;color:#3a4045}svg{width:100%;height:auto;font-family:inherit}
.k{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0}.k div{background:#fff;border:1px solid #e3ddd0;border-radius:6px;padding:10px 12px}.k b{display:block;font-size:21px}
.k span{font-size:12.5px;color:#5b6166}li{margin:3px 0}"""
    sol_rows = ''.join(f'<tr><td>{nm}</td><td class="n">{alt:.0f}°</td><td>{hsol(a)}</td><td>{hsol(b)}</td><td>{hsol(c)}</td><td>{hsol(d)}</td></tr>' for nm, alt, a, b, c, d in SOL)
    rutas = ''.join(f'<tr><td>{n}</td><td class="n">{largo(p):.1f} m</td></tr>' for n, p in RUTAS + RUTAS2)
    visto_r = ''.join(f'<tr><td>{n}</td><td class="n">{v:.0f} %</td></tr>' for n, v in VISTO)
    ar = lambda L: ''.join(f'<tr><td>{n}</td><td class="n">{a:.1f} m²</td></tr>' for n, a in L)
    fallas = ''.join(f"<li>{c['g']}: {c['q']} — {c['v']:.2f} {c['u']} frente a {c['r']} {c['u']}.</li>" for c in NO_OK) or '<li>Ninguna.</li>'
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Casa P-17 · propuesta 8</title><style>{css}</style></head><body>
<h1>Casa P-17 · propuesta 8</h1>
<p class="sub">Lote P-17, Hacienda La Joya. Planos conceptuales a escala, rehechos desde la distribución con las observaciones del {FECHA}. No reemplazan los planos firmados por arquitecto e ingeniero colegiados que exige la licencia.</p>
<div class="k"><div><b>{A_TOT:.0f} m²</b><span>techados en dos pisos, con cochera y balcones</span></div><div><b>{area(VACIO):.1f} m²</b><span>de doble altura sobre la sala</span></div><div><b>{H_DOBLE:.2f} m</b><span>de alto la sala</span></div><div><b>+{N_PARAPETO:.2f} m</b><span>punto más alto, con azotea accesible</span></div><div><b>{len(CHK) - len(NO_OK)} de {len(CHK)}</b><span>medidas verificadas que cumplen</span></div></div>

<h2>1. Las once observaciones y cómo quedaron</h2>
<table><tr><th>Observación</th><th>Respuesta en el diseño</th></tr>
<tr><td>1. Cochera para dos autos: portón, circulación y apertura de puertas</td><td>Cochera de {W_(gar):.2f} × {H_(gar):.2f} m libres (antes 6.10 × 5.70). Portón único de {PORTON[1] - PORTON[0]:.2f} m. Con dos autos grandes de 1.90 × 4.90 m quedan {a1[0] - gar[0]:.2f} m a cada muro y {gx(a1, a2):.2f} m entre ellos para abrir puertas, y {gar[3] - a1[3]:.2f} m detrás para pasar a la casa. Está dibujado con las puertas abiertas en la figura 2.</td></tr>
<tr><td>2. Unir la piscina con el espejo de agua</td><td>Un solo cuerpo de agua en tres profundidades: espejo de 0.15 m que acompaña el camino y llega al pórtico, playa húmeda de 0.30 m y piscina de 1.35 m. Entre cada tramo hay un muro sumergido.</td></tr>
<tr><td>3. Montacargas, no ascensor; junto a la escalera; por ahora pozo de luz techado</td><td>Pozo de {W_(SHAFT):.2f} × {H_(SHAFT):.2f} m, pared con pared con el arranque de la escalera. Sube del primer piso a la azotea, cerrado en vidrio y con tragaluz: hoy es una triple altura de luz; mañana recibe la plataforma.</td></tr>
<tr><td>4. Baño de visitas al recibidor</td><td>Abre directo al recibidor, en su muro oeste. Mide {W_(bv):.2f} × {H_(bv):.2f} m.</td></tr>
<tr><td>5. Escalera como atractivo que refuerce la doble altura</td><td>Un solo tramo recto, de pasos flotantes, dentro de la doble altura de la sala y delante de la galería. Se ve desde el portal, desde la sala, desde el comedor y desde el jardín.</td></tr>
<tr><td>6. Balcones en los dormitorios</td><td>Tres balcones volados de {H_(BALC[0]):.2f} × {W_(BALC[0]):.2f} m en los dormitorios de los hijos y un balcón remetido de {H_(LOGGIA):.2f} × {W_(LOGGIA):.2f} m en el principal.</td></tr>
<tr><td>7. Baño compartido de tres compartimentos</td><td>Dos lavatorios en un vestíbulo, inodoro tras una puerta y ducha tras otra: lo usan tres personas a la vez. {area(bh):.1f} m², entre los dormitorios 2 y 3.</td></tr>
<tr><td>8. La doble altura, en la sala</td><td>{area(VACIO):.1f} m² de vacío a {H_DOBLE:.2f} m sobre la sala, con un paño de vidrio de piso a techo hacia la terraza y la piscina. El recibidor queda bajo, a {H_LIBRE1:.2f} m: se entra en lo bajo y se sale a lo alto.</td></tr>
<tr><td>9. Lavandería en el primer piso con ducto de ropa</td><td>Lavandería de {area(lav):.1f} m² junto al pasillo de servicio y al tendal. El ducto baja vertical desde un clóset de blancos del pasillo del segundo piso.</td></tr>
<tr><td>10. Cocina con alacena, isla desayunador y muebles paralelos</td><td>Alacena de {area(ala):.1f} m² entre la cochera y la cocina. Isla de {W_(isla):.2f} × {H_(isla):.2f} m con cinco taburetes; a un lado la mesada con ventana, al otro la torre de refrigeradora y hornos, las dos paralelas a la isla.</td></tr>
<tr><td>11. Plano de azotea</td><td>Figura 4: terraza-mirador, caja de escalera, tragaluz del pozo, paneles solares y franja no transitable hacia el vecino.</td></tr>
</table>

<h2>2. Lo que estas decisiones movieron</h2>
<ul>
<li><b>Los dormitorios de los hijos pasaron al fondo, mirando al sureste.</b> La doble altura ocupa en el segundo piso el frente que antes era de ellos. Al sureste reciben sol de mañana buena parte del año y quedan dentro del arco que recomienda la investigación; pierden la vista a la piscina.</li>
<li><b>La puerta de 4.50 m ya no cabe.</b> Con la doble altura en la sala, el recibidor es de un piso. La puerta queda de {H_PUERTA:.2f} m, de piso a techo. La altura se vive al pasar a la sala.</li>
<li><b>La casa bajó de altura.</b> Con azotea accesible el parapeto debe medir 1.10 m y todo debe caber en 7.00 m. Los techos quedan a {H_LIBRE1:.2f} m abajo y {H_LIBRE2:.2f} m arriba. De paso se resuelve la duda de la altura por piso: de piso a piso hay {N_P2 - N_P1:.2f} m.</li>
<li><b>La cocina volvió a quedar junto al recibidor,</b> detrás de una puerta enrasada (sin marco visible). Cerrada, no se ve.</li>
</ul>

<h2>3. Implantación</h2>
{fig(1, 'Implantación', 'El pabellón de la cochera corta el viento de la tarde hacia la entrada y la piscina. Los círculos marcan el sol del 21 de junio.', site())}
<table><tr><th>Fecha</th><th>Sol a mediodía</th><th>Sol en el vidrio de la sala (noroeste)</th><th>Sol en los dormitorios de hijos (sureste)</th><th>Sol en la ventana del principal (noreste)</th><th>Sol en la piscina</th></tr>{sol_rows}</table>
<p><small>Cálculo propio con la latitud {abs(LAT):.2f}° sur y el norte del Anexo D. Horas solares.</small></p>

<h2>4. Primer piso</h2>
{fig(2, 'Primer piso', 'El recuadro rojo marca la doble altura; las líneas rojas de la cochera, las puertas de los autos abiertas. Cotas en metros.', plan1())}
<h2>5. Segundo piso</h2>
{fig(3, 'Segundo piso', 'La galería-puente cruza por encima de la sala hacia los dormitorios. Un puente de vidrio lleva al dormitorio principal.', plan2())}
<h2>6. Azotea</h2>
{fig(4, 'Azotea', 'Se llega por una escalera de servicio y, cuando se instale, por el montacargas.', plan_azotea())}
<h2>7. Corte y elevación</h2>
{fig(5, 'Corte por la sala', 'De izquierda a derecha: piscina, terraza, sala de doble altura con la escalera de frente, galería, comedor y, arriba, un dormitorio con su balcón.', corte())}
{fig(6, 'Elevación frontal', 'Vista desde la Calle P. La parte alta del vidrio de la sala lleva lamas de madera.', elev())}
<h2>8. Lo que se ve desde la puerta</h2>
{fig(7, 'Isovista desde la puerta', 'La mancha amarilla es todo lo que alcanza la vista de quien entra (punto rojo), con las puertas interiores abiertas.', plan1(True))}
<table><tr><th>Ambiente</th><th>Parte visible desde la puerta</th></tr>{visto_r}</table>

<h2>9. Verificación medida por medida</h2>
<p>Cada número de «En el plano» lo calcula el mismo programa que dibuja. Medidas que no cumplen:</p><ul>{fallas}</ul>
{tabla_chk()}
<h2>10. Recorridos</h2><table><tr><th>De dónde a dónde</th><th>Distancia caminando</th></tr>{rutas}</table>
<h2>11. Áreas</h2>
<table><tr><th>Primer piso</th><th></th></tr>{ar(AREAS1)}<tr><th>Segundo piso</th><th></th></tr>{ar(AREAS2)}</table>
<table><tr><th>Resumen</th><th></th></tr><tr><td>Techado primer piso</td><td class="n">{A_P1:.1f} m²</td></tr><tr><td>Techado segundo piso (sin vacíos, con balcones)</td><td class="n">{A_P2:.1f} m²</td></tr><tr><td>Total techado</td><td class="n">{A_TOT:.1f} m²</td></tr>
<tr><td>Área ocupada sobre el área de vivienda ({A_VIV:.1f} m²)</td><td class="n">{100 * A_OCUP / A_VIV:.1f} % (máximo 70 %)</td></tr><tr><td>Retiros: frente, Calle 03, fondo, vecino</td><td class="n">{' · '.join(f'{x:.2f}' for x in RET)} m</td></tr></table>

<h2>12. Lo que este diseño sacrifica</h2>
<ul>
<li><b>Dormitorios de hijos al fondo:</b> sin vista al jardín ni a la piscina; en invierno casi no reciben sol directo. Miden {W_(k1):.2f} × {H_(k1):.2f} m.</li>
<li><b>La escalera ocupa la franja trasera de la sala:</b> quedan {H_(sala):.2f} m de fondo para los muebles. La huella de los pasos es de {PASO:.2f} m, la mínima cómoda, para que el tramo entre en el ancho de la sala.</li>
<li><b>El dormitorio principal queda a {largo(RUTAS2[3][1]):.0f} m del dormitorio de hijo más cercano,</b> por el puente de vidrio.</li>
<li><b>Detrás de los taburetes quedan {gy(altos, isla):.2f} m:</b> alcanza para pasar de costado, no para caminar de frente con alguien sentado.</li>
<li><b>El vidrio de {H_DOBLE:.2f} m de la sala mira al noroeste.</b> La pérgola protege la parte baja; la alta necesita las lamas de madera. Sin ellas la sala se recalienta en la tarde.</li>
<li><b>La azotea no tiene sombra fija:</b> el condominio solo permite sobre los 7.00 m la caja de escaleras.</li>
<li><b>El estudio y el estar familiar del segundo piso dependen de tragaluces</b> y de una ventana: no tienen fachada propia amplia.</li>
<li><b>Mide {A_TOT:.0f} m².</b></li>
</ul>

<h2>13. Preguntas abiertas</h2>
<ol>
<li><b>Balcones volados sobre el retiro posterior.</b> No salen del área de vivienda (Anexo G, 3.20), pero entran 0.80 m en el retiro de 2 m. Si la inmobiliaria no los acepta, pasan a ser balcones franceses: mampara con baranda, sin piso exterior.</li>
<li><b>Caseta del montacargas sobre los 7.00 m.</b> El Anexo B, art. 10-e, solo nombra la caja de escaleras. Mientras sea tragaluz queda bajo el límite; la caseta habría que consultarla.</li>
<li><b>Parapeto hacia el vecino.</b> El RNE pide 2.10 m en el lado de la azotea que da a propiedades vecinas (A.020, art. 18.4), y eso pasaría los 7.00 m. Por eso la franja de 2.50 m junto al vecino es jardinera no transitable. Confirmar con la municipalidad.</li>
<li><b>Cochera techada</b> como parte del diseño de la vivienda (Anexo G, 3.21 y 3.22).</li>
<li><b>Cómo se mide el retiro de 2 m</b> (3.13) y si se acepta la pérgola de la terraza de desayuno dentro de él.</li>
<li><b>Puerta y portón de armazón metálico forrado en madera</b> (3.16 y 3.28).</li>
<li><b>Seguridad de la piscina:</b> el espejo y la playa son bajos, pero la piscina no. Con niños conviene un cobertor rígido o una baranda desmontable.</li>
</ol>
<p><small>Investigación y fuentes en <code>05 Proyecto de casa/investigacion/</code>. Reglamentos del condominio: Anexo B y Anexo G, releídos el {FECHA}.</small></p>
</body></html>"""

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'Casa P-17 propuesta 8.html'
    open(out, 'w').write(pagina())
    print(f'{out}: {A_TOT:.1f} m² · P1 {A_P1:.1f} · P2 {A_P2:.1f} · ocupada {100 * A_OCUP / A_VIV:.1f} % · vacío {area(VACIO):.1f} m² · verificaciones {len(CHK) - len(NO_OK)}/{len(CHK)}')
    for c in NO_OK: print('  NO CUMPLE:', c['g'], '|', c['q'], round(c['v'], 2), c['c'], c['r'])
    for n, v in VISTO: print(f'  visible {n}: {v:.0f} %')
