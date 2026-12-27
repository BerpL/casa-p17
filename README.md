# Casa del lote P-17 · Hacienda La Joya

Proyecto de una casa unifamiliar en el lote P-17 de Hacienda La Joya (La Joya, Arequipa, Perú): la propuesta de diseño vigente, la normativa que la rige y la investigación en que se apoya.

**Estado:** propuesta 8, en revisión. Son planos conceptuales a escala. No reemplazan los planos firmados por arquitecto e ingeniero colegiados que exige la licencia de edificación.

## Para empezar

```bash
git clone https://github.com/BerpL/casa-p17.git
```

1. Abre `propuesta-8/Casa P-17 propuesta 8.html` en el navegador: tiene las siete láminas, la verificación de 110 medidas y lo que el diseño sacrifica.
2. Lee `NORMATIVA.md`: todas las reglas del condominio y del RNE, numeradas y con fuente, y las preguntas que siguen abiertas.
3. Para trabajar en CAD, abre los archivos de `propuesta-8/dxf/`.

## Qué hay

| Carpeta | Contenido |
|---|---|
| `propuesta-8/` | Documento completo en HTML, láminas en PNG y en SVG (vectorial), plantas en DXF y el código que lo genera todo |
| `NORMATIVA.md` | Lista de comprobación: datos del lote, 27 reglas del condominio, 19 requisitos del RNE y 9 preguntas abiertas |
| `terreno/` | Plano de lotización (Anexo C), plano del lote con áreas y linderos (Anexo D) y memoria descriptiva de la habilitación (Anexo F) |
| `reglamentos-condominio/` | Reglamento interno de la Quinta P (Anexo B) y reglamento de construcción (Anexo G) |
| `investigacion/` | Tres notas con fuentes: medidas ergonómicas, normas RNE, y criterios de distribución y clima |
| `investigacion/normas-oficiales/` | PDF oficiales del RNE (A.010, A.020, A.120, A.130, EM.070, EM.110, IS.010, E.040, G.040), reglamento sanitario de piscinas y normales climáticas de SENAMHI para La Joya |
| `investigacion/datos-clima/` | Radiación, viento y temperatura de La Joya (NASA POWER, ERA5, Global Solar Atlas) |
| `CLAUDE.md` | Reglas para trabajar este repositorio con un asistente: comprobar cada pedido contra la normativa y avisar antes de dibujar |

## Los DXF

- Unidades: metros. Una unidad de dibujo es un metro.
- Eje X hacia la Calle 03. La Calle P queda arriba, igual que en las láminas.
- Norte verdadero: 42.28° en sentido horario desde +Y.
- Capas: `LOTE`, `AREA_VIVIENDA`, `VOLUMEN` (cara exterior de los muros), `AMBIENTE` (cara interior de cada ambiente), `VANO_PUERTA`, `VANO_VENTANA`, `MAMPARA`, `MUEBLE`, `ESCALERA`, `VACIO`, `POZO_MONTACARGAS`, `BALCON`, `AGUA`, `TERRAZA`, `AZOTEA`, `PROYECCION`, `TEXTO`.
- Son esquemáticos: los muros no están rayados; quedan definidos entre `VOLUMEN` y `AMBIENTE`. Muros exteriores de 0.25 m e interiores de 0.15 m.
- Formato DXF R12 en texto. Se generaron por código y no se han abierto todavía en AutoCAD, Revit ni ArchiCAD: si alguno no los lee, las láminas SVG también se importan.

## Niveles

| Nivel | Cota |
|---|---|
| Vía | 0.00 |
| Primer piso | +0.15 |
| Segundo piso | +3.10 |
| Azotea | +5.90 |
| Tope de parapeto | +7.00 |
| Tope de la caja de escalera | +8.20 |

## Rehacer los planos

Solo hace falta Python 3; para pasar las láminas a PNG, `rsvg-convert`.

```bash
python3 propuesta-8/fuente/generar_planos_v8.py "propuesta-8/Casa P-17 propuesta 8.html"
python3 propuesta-8/fuente/exportar_dxf.py propuesta-8/dxf
```

Toda la geometría está al inicio de `generar_planos_v8.py`: volúmenes, ambientes, vanos y muebles, en metros. El mismo archivo calcula la tabla de verificación, así que un cambio que rompa una medida aparece en rojo.

## Lo que no está aquí

- **Reglamento general de la Hacienda (Anexo A).** Trae nombres y documentos de identidad de terceros, y no contiene normas de construcción.
- **Guías y libros de terceros** (NKBA, Neufert, Panero y Zelnik, guías británicas, artículos). No se redistribuyen: cada uno está citado con su enlace en las notas de `investigacion/`.
- **Contrato, cronograma y pagos.**
- **Propuestas anteriores y el recorrido 3D.**

## Derechos

Los reglamentos y planos del condominio pertenecen a Inmobiliaria Esperanza Real S.A.; se incluyen como referencia del proyecto. Las normas del RNE son documentos oficiales del Estado peruano. El diseño y el código son de los propietarios del lote.
