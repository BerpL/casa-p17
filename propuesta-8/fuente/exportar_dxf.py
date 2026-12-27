#!/usr/bin/env python3
"""Exporta la propuesta 8 a DXF (formato de intercambio de AutoCAD, R12) para abrirla en AutoCAD, Revit, ArchiCAD, SketchUp o QGIS.
Unidades: metros (1 unidad = 1 m). Eje X = u (hacia la Calle 03). Eje Y = -v: la Calle P queda arriba, igual que en las láminas.
El norte verdadero está a 42.28° en sentido horario desde +Y (dato medido en el Anexo D).
Uso: python3 exportar_dxf.py carpeta_de_salida"""
import os, sys
sys.argv, _argv = [sys.argv[0]], sys.argv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import generar_planos_v8 as P

CAPAS = dict(LOTE=3, AREA_VIVIENDA=3, VOLUMEN=7, AMBIENTE=8, VANO_PUERTA=1, VANO_VENTANA=5, MAMPARA=4, MUEBLE=9, AGUA=5, TERRAZA=30, ESCALERA=6,
             VACIO=1, POZO_MONTACARGAS=1, BALCON=30, TEXTO=7, AZOTEA=2, PROYECCION=8)

class DXF:
    def __init__(s): s.e = []
    def _v(s, x, y): return f'10\n{x:.4f}\n20\n{-y:.4f}\n30\n0.0\n'
    def poly(s, pts, capa, cerrada=True):
        s.e.append(f'0\nPOLYLINE\n8\n{capa}\n66\n1\n70\n{1 if cerrada else 0}\n10\n0.0\n20\n0.0\n30\n0.0\n')
        for x, y in pts: s.e.append(f'0\nVERTEX\n8\n{capa}\n' + s._v(x, y))
        s.e.append(f'0\nSEQEND\n8\n{capa}\n')
    def rect(s, r, capa): s.poly([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], capa)
    def linea(s, a, b, capa): s.e.append(f'0\nLINE\n8\n{capa}\n10\n{a[0]:.4f}\n20\n{-a[1]:.4f}\n30\n0.0\n11\n{b[0]:.4f}\n21\n{-b[1]:.4f}\n31\n0.0\n')
    def texto(s, x, y, t, h=0.22, capa='TEXTO'): s.e.append(f'0\nTEXT\n8\n{capa}\n10\n{x:.4f}\n20\n{-y:.4f}\n30\n0.0\n40\n{h}\n1\n{t}\n')
    def guardar(s, ruta):
        tab = '0\nSECTION\n2\nTABLES\n0\nTABLE\n2\nLTYPE\n70\n1\n0\nLTYPE\n2\nCONTINUOUS\n70\n0\n3\nSolid line\n72\n65\n73\n0\n40\n0.0\n0\nENDTAB\n0\nTABLE\n2\nLAYER\n70\n' + str(len(CAPAS)) + '\n' + ''.join(f'0\nLAYER\n2\n{n}\n70\n0\n62\n{c}\n6\nCONTINUOUS\n' for n, c in CAPAS.items()) + '0\nENDTAB\n0\nENDSEC\n'
        open(ruta, 'w', encoding='latin-1', errors='replace').write(tab + '0\nSECTION\n2\nENTITIES\n' + ''.join(s.e) + '0\nENDSEC\n0\nEOF\n')

NOMBRE = dict(gar='Cochera', cor='Pasillo de servicio', dep='Deposito y bombas', clo='Closet de servicio', bv='Bano de visitas', lav='Lavanderia', ala='Alacena', srv='Deposito',
              rec='Recibidor', coc='Cocina', gr='Sala y comedor', k1='Dormitorio 2', bh='Bano compartido', k2='Dormitorio 3', k3='Dormitorio 4', cor2='Pasillo', fam='Estar familiar',
              fam2='Vestibulo alto', est='Estudio', pas2='Paso', duc='Closet de blancos y ducto de ropa', eaz='Escalera a la azotea', dp='Dormitorio principal', vest='Vestidor', bp='Bano principal')
def vanos(d, ops):
    for o in ops:
        a, b, c, e = o['r']; k = o['kind'][:3]
        if e - c < 0.01 or b - a < 0.01: continue
        d.rect((a, c, b, e), 'VANO_PUERTA' if k in ('doo', 'cut') else ('MAMPARA' if k == 'mam' else 'VANO_VENTANA'))
def ambientes(d, R):
    for k, _, x0, y0, x1, y1 in R:
        d.rect((x0, y0, x1, y1), 'AMBIENTE'); d.texto(x0 + 0.15, y0 + 0.45, f'{NOMBRE.get(k, k)} {(x1 - x0) * (y1 - y0):.1f} m2', 0.16)
def lote(d):
    d.poly(P.LOT, 'LOTE'); d.poly(P.VIV, 'AREA_VIVIENDA')
    for r in (P.POOL, P.PLAYA, P.ESPEJO_NS, P.ESPEJO_EO): d.rect(r, 'AGUA')
    for r in (P.DECK, P.PERG, P.TERR_NE, P.TENDAL): d.rect(r, 'TERRAZA')
    d.texto(P.POOL[0] + .3, P.POOL[1] + .6, 'Piscina h=1.35'); d.texto(P.PLAYA[0] + .1, P.PLAYA[1] + .6, 'Playa h=0.30', 0.14); d.texto(P.ESPEJO_NS[0] + .1, P.ESPEJO_NS[1] + .6, 'Espejo h=0.15', 0.14)

def piso1():
    d = DXF(); lote(d)
    for r in (P.GAR, P.NECK, P.BAR_W, P.BAR_E): d.rect(r, 'VOLUMEN')
    d.rect(P.PORCH, 'PROYECCION'); ambientes(d, P.R1); vanos(d, P.OPS1)
    d.rect((P.DOOR[0], 8.55, P.DOOR[1], 8.80), 'VANO_PUERTA'); d.rect((P.PORTON[0], 0.0, P.PORTON[1], 0.25), 'VANO_PUERTA')
    d.rect(P.SHAFT, 'POZO_MONTACARGAS'); d.rect(P.VACIO, 'VACIO'); d.rect(P.GALERIA, 'PROYECCION'); d.rect(P.CELOSIA, 'MUEBLE')
    for r in P.F1.values(): d.rect(r, 'MUEBLE')
    d.rect((P.PLAT0[0], P.LANE[0], P.PLAT0[1], P.LANE[1]), 'ESCALERA'); d.rect((P.PLAT1[0], P.LANE[0], P.PLAT1[1], P.LANE[1]), 'ESCALERA')
    for i in range(15): d.linea((P.PLAT0[1] + i * P.PASO, P.LANE[0]), (P.PLAT0[1] + i * P.PASO, P.LANE[1]), 'ESCALERA')
    d.texto(P.PLAT0[0], P.LANE[0] - .1, f'17 contrapasos de {P.CP:.4f}; paso {P.PASO:.2f}; sube hacia +X', 0.12)
    d.texto(0, -1.0, f'PRIMER PISO  NPT +{P.N_P1:.2f}  altura libre {P.H_LIBRE1:.2f}  (unidades: metros)', 0.3)
    return d
def piso2():
    d = DXF(); lote(d)
    for r in (P.UP, P.GAR, P.PUENTE): d.rect(r, 'VOLUMEN')
    ambientes(d, P.R2); vanos(d, P.OPS2); d.rect(P.SHAFT, 'POZO_MONTACARGAS'); d.rect(P.VACIO, 'VACIO'); d.rect(P.GALERIA, 'AMBIENTE'); d.rect(P.LOGGIA, 'BALCON')
    for b in P.BALC: d.rect(b, 'BALCON')
    for r in list(P.F2.values()) + [m for a in P.K_A for m in P.cuarto(a).values()]: d.rect(r, 'MUEBLE')
    for r in (P.WC_H, P.DUCHA_H, P.LAV_H): d.rect(r, 'AMBIENTE')
    d.rect(P.ESC_AZ, 'ESCALERA'); d.texto(P.ESC_AZ[0], P.ESC_AZ[3] + .2, f'a la azotea: 16 contrapasos de {P.CP_AZ:.4f}; paso {P.PASO_AZ:.2f}', 0.12)
    d.rect((P.PLAT0[0], P.LANE[0], P.PLAT1[1], P.LANE[1]), 'ESCALERA'); d.texto(P.VACIO[0] + .3, P.VACIO[1] + 1.0, f'Vacio de la sala h={P.H_DOBLE:.2f}')
    d.texto(0, -1.0, f'SEGUNDO PISO  NPT +{P.N_P2:.2f}  altura libre {P.H_LIBRE2:.2f}  (unidades: metros)', 0.3)
    return d
def azotea():
    d = DXF(); lote(d)
    for r in (P.UP, P.GAR): d.rect(r, 'VOLUMEN')
    d.rect(P.CAJA, 'AZOTEA'); d.rect(P.CAJA_M, 'POZO_MONTACARGAS'); d.rect((2.9, 12.6, 14.6, 16.7), 'AZOTEA'); d.rect((0.2, 12.2, 2.7, 16.85), 'AZOTEA')
    d.texto(3.2, 13.2, 'Terraza-mirador'); d.texto(0.3, 12.6, 'Jardinera no transitable', 0.14); d.texto(0.1, 8.0, 'Caja de escalera', 0.14)
    d.texto(0, -1.0, f'AZOTEA  NPT +{P.N_TECHO:.2f}  tope de parapeto +{P.N_PARAPETO:.2f}  tope de caja de escalera +{P.N_TECHO + P.H_CAJA:.2f}', 0.3)
    return d

if __name__ == '__main__':
    out = _argv[1] if len(_argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    for nombre, f in (('1 Primer piso', piso1), ('2 Segundo piso', piso2), ('3 Azotea', azotea)):
        f().guardar(os.path.join(out, nombre + '.dxf')); print(os.path.join(out, nombre + '.dxf'))
