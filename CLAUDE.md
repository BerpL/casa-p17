# Casa del lote P-17, Hacienda La Joya

Repositorio de trabajo de la casa. La propietaria que lo usa es arquitecta: se le habla como a una colega, con términos técnicos.

## Regla principal

Antes de dibujar o cambiar algo, comprueba el pedido contra `NORMATIVA.md`.

- Si el pedido incumple una regla, **dilo antes de hacerlo**: qué regla, con su número (C7, R9…), su fuente y por cuánto se incumple. Propón la variante más cercana que sí cumple.
- Si el pedido toca una pregunta abierta de `NORMATIVA.md` (sección 4), dilo también: el diseño puede cambiar según la respuesta.
- Si la regla no está en `NORMATIVA.md`, búscala en los PDF de `reglamentos-condominio/` y de `investigacion/normas-oficiales/`. Si no se puede confirmar, márcalo **⚠ NO VERIFICADO**. No inventes artículos.
- Si ella decide seguir adelante con algo que incumple, hazlo, pero deja el incumplimiento escrito en el documento.

## Cómo se trabaja

- Siempre en español.
- Cada norma o dato oficial lleva fuente y fecha de consulta.
- Esto no reemplaza los planos firmados por arquitecto e ingeniero colegiados que exige la licencia de edificación.
- No se guardan DNI, contraseñas ni datos de pago en este repositorio. Es público.
- Nada de trámites ni envíos a la inmobiliaria o a la municipalidad sin el sí de los propietarios.

## El diseño vigente

`propuesta-8/` es la propuesta en revisión. Se genera por código:

```bash
python3 propuesta-8/fuente/generar_planos_v8.py "propuesta-8/Casa P-17 propuesta 8.html"
python3 propuesta-8/fuente/exportar_dxf.py propuesta-8/dxf
```

El generador calcula la verificación medida por medida: si un cambio rompe una medida, la fila sale en rojo. Tras cada cambio, vuelve a generar y revisa esa tabla.

Sistema de coordenadas del generador: `u` hacia la Calle 03, `v` hacia el fondo, en metros. El origen es la esquina de la caja edificable más cercana a la Calle P y al lote P-16.
