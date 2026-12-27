# 03 · Criterios de distribución y de clima para juzgar el plano

Investigación hecha el 26/12/2026 para la casa del lote P-17 (La Joya, Arequipa). No trae medidas de muebles ni artículos del reglamento (eso está en `01 Medidas ergonomicas.md` y `02 Normas RNE.md`): trae **criterios de diseño con respaldo**, cada uno convertido en una comprobación que se puede hacer sobre el plano.

Esto no reemplaza al arquitecto ni al ingeniero colegiado. Sirve para revisar una distribución antes de dibujarla en 3D.

## Cómo leer este documento

- Cada criterio tiene un código (`A-127`, `SS-3`, `CL-7`…), lo que dice la fuente, **cómo comprobarlo en el plano**, la fuente con enlace y la fecha de consulta.
- Marca de verificación:
  - **✔** = lo leí en la fuente abierta (página o PDF).
  - **◐** = lo vi solo en un resumen de buscador o de segunda mano; sirve como pista, no como prueba.
  - **⚠ NO VERIFICADO** = no pude abrir ninguna fuente que lo confirme.
- Los PDF en que me apoyo están en `investigacion/fuentes/` (lista al final).
- **Hemisferio.** Alexander y casi toda la bibliografía en inglés escriben para el hemisferio norte, donde el sol pasa por el sur. En La Joya (16.6° S) el sol pasa por el **norte** casi todo el año, así que donde el libro dice «sur» aquí se lee «norte». Ojo: entre el 5 de noviembre y el 5 de febrero, aproximadamente, el sol de mediodía pasa por el **sur** y casi vertical (cálculo propio, sección B2).
- **El lote está girado unos 45°.** Según `Expediente.md`, la Calle P queda al noroeste, la Calle 03 al noreste y la Calle UC 2404 al sureste. Las cuatro caras de la casa miran entonces, aproximadamente, a **noroeste (NO), noreste (NE), sureste (SE) y suroeste (SO)**. Ninguna mira al norte puro. El acimut exacto de cada cara (ángulo respecto del norte) debe salir del generador de planos.

### Palabras que se usan

| Término | Qué significa |
|---|---|
| Patrón | En el libro de Alexander, una regla de diseño con número: plantea un problema y da una solución. |
| Sintaxis espacial (*space syntax*) | Método de análisis nacido en University College London: convierte el plano en un grafo (ambientes = puntos, puertas = líneas) y mide qué tan «cerca» o «lejos» queda cada ambiente de los demás. |
| Profundidad | Número de ambientes que hay que atravesar para llegar a uno desde la puerta de calle. |
| Integración | Qué tan pocos pasos separan a un ambiente de **todos** los demás. El más integrado es el «centro» real de la casa. |
| Anillo | Recorrido circular: se puede ir de A a B por dos caminos distintos. Lo contrario es un «fondo de saco». |
| Isovista | Todo lo que se ve desde un punto sin moverse. |
| Perspectiva y refugio | Teoría de Jay Appleton (1975): preferimos sitios donde vemos lejos (perspectiva) con la espalda protegida (refugio). |
| Compresión y expansión | Pasar por un espacio bajo antes de entrar a uno alto, para que el alto se sienta más alto. |
| Espacios servidos y sirvientes | Idea de Louis Kahn: los ambientes donde se vive (servidos) se separan de los que los atienden (sirvientes): baños, cocina, depósitos, escaleras, ductos. |
| Amplitud térmica | Diferencia entre la temperatura máxima del día y la mínima de la noche. |
| Masa o inercia térmica | Capacidad de muros y losas pesados de guardar calor o frescor y devolverlo horas después. |
| Ventilación nocturna | Abrir de noche para que el aire frío enfríe muros y losas. |
| Alero / parasol horizontal | Voladizo sobre la ventana. Tapa el sol alto. |
| Parasol vertical, lama, celosía | Elementos verticales o tramas delante del vidrio. Tapan el sol bajo y lateral. |
| VSA (ángulo vertical de sombra) | Ángulo con que el sol «entra» por una ventana visto en corte. Para tapar todo el vidrio, el alero debe volar `altura del vidrio ÷ tan(VSA)`. |
| Relación de alero | Vuelo del alero dividido entre la altura que debe sombrear (del alféizar al alero). 0.50 = vuela la mitad de esa altura. |
| Barlovento / sotavento | El lado desde donde viene el viento / el lado protegido. |
| Transmitancia (U) | Cuánto calor deja pasar un muro o techo. Más baja = aísla mejor. |

---

## Resumen: lo que más pesa al juzgar el plano

1. **Secuencia de intimidad** desde la calle: transición → recibidor → zona social → zona familiar → dormitorios (`A-112`, `A-127`, `A-130`, `SS-4`).
2. **El recibidor es un ambiente propio**, no un comedor ni una sala por la que se pasa (`A-130`, `SS-2`, `PR-1`).
3. **Desde la puerta de calle abierta no se ven** puertas de dormitorio, baños ni la zona de trabajo de la cocina (`SS-5`).
4. **El espacio de vida diaria (cocina-comedor-estar) es el más integrado** de la casa y está en un anillo (`SS-1`, `SS-3`, `A-129`, `A-131`, `A-139`).
5. **Franjas sirvientes continuas** (baños, lavandería, depósitos, escalera, ascensor, ductos) y, de preferencia, hacia el suroeste (`PR-2`, `CL-6`).
6. **Estar principal en la esquina norte**, con vidrio a NE y NO; dormitorios a NE o SE; ningún dormitorio al oeste, NO o SO (`CL-4`, `CL-5`, `A-128`, `A-138`).
7. **Cada fachada con su sombra**: alero al N/NE, pérgola profunda más elementos verticales o regulables al NO, casi sin vidrio y con celosía al SO (`CL-7`).
8. **Casa pesada, sombreada y ventilada de noche**: la amplitud térmica oficial es de 14 a 19 °C (`CL-2`, `CL-3`).
9. **Terraza y piscina al norte o noreste del volumen**, a sotavento del viento de la tarde, que viene del sur-suroeste (`CL-10`, `CL-11`, `A-105`, `A-161`).
10. **Doble altura con control**: antesala baja antes del vestíbulo alto, salida de aire arriba, dormitorios con puerta y sin abrir directo al vacío, superficies absorbentes (`PS-2`, `PS-4`, `PS-5`).

---

# PARTE A · Teoría de distribución

## A1. Christopher Alexander, *A Pattern Language* (1977)

Fuente de todos: Alexander, Ishikawa, Silverstein y otros, *A Pattern Language: Towns, Buildings, Construction*, Oxford University Press, 1977. La numeración la comprobé en el índice de la web oficial [patternlanguage.com][apl-indice]. Los enunciados de problema y solución de cada patrón los leí en el índice de patrones de [urbigenous.net][apl-urb] (página por patrón, enlazada en cada fila) y el patrón 159 completo en [patternlanguage.com][apl159]. El libro tiene derechos de autor: aquí va resumen, no copia. Lo que el libro argumenta más allá del enunciado (ejemplos, cifras secundarias) **no lo pude leer** y no se incluye.

**Corrección de numeración respecto del encargo:** «Muros gruesos» es el patrón **197** (no 173; el 173 es «Muro de jardín»). «Clósets entre ambientes» es el **198**. «Lugar soleado» es el **161**; «Exteriores al sur» es el **105**.

| Código | Patrón | Qué prescribe | Cómo comprobarlo en el plano | Fuente | Consulta |
|---|---|---|---|---|---|
| A-112 | Transición de entrada (112) | Entre la calle y la puerta debe haber un espacio de transición. El camino pasa por él y se marca con cambio de piso, cambio de nivel y, sobre todo, **cambio de vista**. Un portal o cambio de cerramiento ayuda. | Dibujar el recorrido calle → puerta. Debe tener al menos: un cambio de dirección o de vista, un cambio de pavimento y un cambio de nivel. Falla si la puerta se ve de frente y se llega en línea recta sin nada intermedio. El espejo de agua que se cruza cuenta como transición si obliga a cambiar de paso y de vista. | [112][p112] ✔ | 26/12/2026 |
| A-127 | Gradiente de intimidad (127) | Ordenar los espacios en secuencia: empieza en la entrada y lo más público, sigue por zonas cada vez más privadas y termina en lo más privado. Sin esa secuencia, toda visita resulta incómoda. | Numerar cada ambiente por profundidad desde la puerta (1, 2, 3…). Orden esperado: recibidor < sala/comedor de visitas < cocina y estar familiar < dormitorios de hijos < dormitorio principal. Falla si para llegar a un ambiente social hay que pasar junto a un dormitorio, o si un dormitorio queda a menos pasos de la puerta que la sala. | [127][p127] ✔ | 26/12/2026 |
| A-128 | Sol interior (128) | Los ambientes más importantes van en el lado del sol (sur en el libro; **norte aquí**). Edificio alargado este-oeste. Ajuste fino: zona común a pleno sol, dormitorios al sol de la mañana (SE en el libro; **NE aquí**), porche al sol de la tarde (SO en el libro; **NO aquí**). | Marcar en planta la cara de cada ambiente. Estar y comedor diario: cara NE y/o NO. Dormitorios: NE. Terraza de tarde: NO, con sombra. Falla si el lado norte del lote lo ocupan cochera, depósitos o baños. Ver ajuste al clima en `CL-4`. | [128][p128] ✔ | 26/12/2026 |
| A-129 | Zonas comunes en el corazón (129) | Un único espacio común en el centro de gravedad de la casa, colocado de modo que los recorridos de entrada y salida pasen **tangentes** a él: se pasa al lado, no por el medio. | Trazar las rutas puerta → dormitorios y puerta → cocina. Deben rozar el estar familiar sin cruzarlo en diagonal ni evitarlo del todo. Falla si se puede ir de la calle al dormitorio sin ver a nadie, o si hay que atravesar el estar por el centro. | [129][p129] ✔ | 26/12/2026 |
| A-130 | Recibidor (130) | En la entrada principal, un ambiente **luminoso** que marca el ingreso y queda a caballo entre afuera y adentro: una parte exterior (como un porche) y una parte interior (como un hall o salita). Al llegar y al salir hace falta un sitio por donde pasar. | El recibidor debe aparecer en el plano como ambiente con nombre y área propios, con luz natural y con una parte cubierta exterior. Falla si la puerta abre directamente a un comedor o a la sala, o si el «recibidor» es solo el barrido de la puerta. | [130][p130] ✔ | 26/12/2026 |
| A-131 | El flujo por los ambientes (131) | Evitar pasillos. Usar los ambientes comunes como circulación, encadenados o en **anillo**, con los privados abriendo a ellos. La circulación debe ser generosa y con vistas (chimenea, ventanas grandes). | Contar metros de pasillo puro: lo menos posible. Buscar al menos un anillo en la zona social (por ejemplo sala ↔ comedor ↔ cocina ↔ terraza ↔ sala). Falla si todos los ambientes cuelgan de un único pasillo. Tensión con `SS-5`: el anillo no debe pasar por zonas privadas. | [131][p131] ✔ | 26/12/2026 |
| A-132 | Pasillos cortos (132) | Los pasillos que queden: cortos, con proporción de ambiente, con luz natural (lo mejor, ventanas a todo lo largo), mobiliario o libreros. | Cada pasillo: ¿tiene ventana?, ¿su largo es menor que unas pocas veces su ancho?, ¿cabe un mueble? Falla el pasillo ciego y largo. El puente flotante debe tratarse como pasillo corto con luz a lo largo. | [132][p132] ✔ | 26/12/2026 |
| A-133 | La escalera como escenario (133) | La escalera principal en posición central y visible. Escalera y entorno se tratan como un solo ambiente; la escalera rodea una o dos paredes; el arranque se ensancha (peldaños amplios, barandas abiertas) para que quien baja se integre a lo que pasa abajo y los peldaños sirvan de asiento. | La escalera debe verse desde el vestíbulo o la zona social y arrancar dentro de un ambiente, no encerrada en una caja. Comprobar que el primer tramo se abre al ambiente. Falla si está escondida detrás de una puerta o al fondo de un pasillo. | [133][p133] ✔ | 26/12/2026 |
| A-134 | Vista zen (134) | Si hay una vista hermosa, no gastarla con un ventanal que la muestra todo el tiempo. Poner la ventana hacia ella en puntos de **paso** (caminos, pasillos, entradas, escaleras, entre ambientes) para verla de reojo al pasar. | Identificar la mejor vista del lote (volcanes, espejo de agua, patio). Al menos una abertura encuadrada hacia ella debe estar en un lugar de paso: el puente, el descanso de la escalera, el recorrido de ingreso. | [134][p134] ✔ | 26/12/2026 |
| A-135 | Tapiz de luz y sombra (135) | Alternar zonas claras y oscuras. La luz debe caer donde se quiere que la gente vaya: asientos, entradas, escaleras, pasos, sitios especiales. Lo demás, más oscuro, para reforzar el contraste. | Pintar en planta las zonas con luz natural directa. Deben coincidir con: puerta, escalera, extremo del puente, lugares de asiento. Falla la iluminación uniforme o la que deja a oscuras justamente la escalera o el ingreso. | [135][p135] ✔ | 26/12/2026 |
| A-136 | Dominio de la pareja (136) | Una parte de la casa claramente separada de las zonas comunes y de los cuartos de los hijos, donde la pareja pueda estar sola. Conectada a los cuartos de los hijos por un recorrido **corto**, pero distinguible. | El dormitorio principal con su antesala, baño y vestidor forma un grupo con un único acceso. Medir el recorrido principal → dormitorios de hijos: corto y sin bajar al primer piso. El pabellón sobre la cochera cumple la separación; verificar que el recorrido a los hijos no sea largo ni pase por lo social. | [136][p136] ✔ | 26/12/2026 |
| A-137 | Dominio de los niños (137) | Camas de los hijos agrupadas hacia el fondo. Desde ahí, un recorrido de juego continuo hasta la calle, que toca los ambientes que más usan (baño, cocina), pasa **al lado** de la zona común y **no** invade las salas tranquilas ni el dominio de la pareja. Sale por puerta propia o por el recibidor y termina en un espacio exterior techado. | Trazar la ruta dormitorios de hijos → jardín → calle. No debe cruzar la sala formal ni la zona de los padres. Debe pasar cerca de un baño y de la cocina. Con tres hijos: los tres dormitorios juntos, con un espacio común propio. | [137][p137] ✔ | 26/12/2026 |
| A-138 | Dormir hacia el este (138) | Orientar la zona de dormir al este para despertar con el sol. También vale al oeste si tiene un patio o terraza al este. El propio libro advierte que es de los patrones más discutidos. | Cada dormitorio: ¿tiene ventana en el arco NE – E – SE? En este lote, caras NE y SE. El sol sale por acimut 65° (junio), 90° (equinoccios) y 114° (diciembre) (cálculo propio): la cara NE recibe el amanecer en invierno y la SE en verano. Ver evidencia en `PS-8`. | [138][p138] ✔ | 26/12/2026 |
| A-139 | Cocina de casa de campo (139) | Cocina más grande de lo habitual, capaz de absorber el estar familiar, **cerca del centro de la zona común** y no al fondo de la casa. Con mesa grande, sillas duras y blandas, mesadas en el perímetro, luminosa y cómoda. Critica la cocina aislada tipo «fábrica». | La cocina de diario debe ser adyacente y abierta (o abrible) al comedor diario y al estar familiar, y quedar a pocos pasos del centro. Debe caber una mesa para la familia de cinco. Compatible con una cocina de trabajo cerrable aparte (ver `PS-6`). | [139][p139] ✔ | 26/12/2026 |
| A-159 | Luz por dos lados de cada ambiente (159) | Cada ambiente con espacio exterior en al menos **dos lados** y ventanas en ambos. Los ambientes con luz por un solo lado deslumbran y la gente los evita. En casas pequeñas, un ambiente por esquina lo resuelve. Si no se puede: ambiente de no más de unos 8 pies (≈ 2.4 m) de fondo con dos ventanas, o techo muy alto, paredes blancas y ventanas altas en derrames profundos. Sin arruinar el espacio exterior ni el techo por exceso de quiebres. | Para cada ambiente habitable (sala, comedor, estar, cocina, dormitorios): contar los lados con ventana al exterior o a patio. Meta: ≥ 2. Si tiene 1, anotar cuál de las excepciones aplica. Es el patrón que el libro considera más decisivo para el éxito de un ambiente. | [159][apl159] ✔ (texto completo) | 26/12/2026 |
| A-105 | Exteriores hacia el sol (105; «sur» en el libro, **norte aquí**) | La gente usa los espacios abiertos soleados y evita los que no lo son. El edificio va en el lado opuesto al sol y el exterior del lado del sol, sin franja profunda de sombra entre ambos. **El enunciado exceptúa los climas desérticos.** | Jardín, terraza y piscina al norte del volumen construido (caras NE y NO). Como La Joya es desierto, aplicar con la excepción: el exterior principal mira al sol **pero** necesita sombra propia (pérgola, árboles) porque la radiación es extrema (`CL-15`). | [105][p105] ✔ | 26/12/2026 |
| A-161 | Lugar soleado (161) | En el patio o jardín del lado del sol, elegir el punto de mejor sol entre la casa y el exterior y convertirlo en un lugar especial. **Debe estar protegido del viento**: un viento constante impide usar el mejor sitio. | Ubicar la terraza principal. Comprobar que tiene un volumen construido o un muro al **sur y suroeste** (de donde viene el viento de la tarde, `CL-10`). | [161][p161] ✔ | 26/12/2026 |
| A-167 | Balcón de seis pies (167) | Balcones, porches, galerías y terrazas de menos de 6 pies (**≈ 1.83 m**) de fondo casi no se usan. Hacerlos de al menos esa profundidad, en parte **metidos en el volumen** y parcialmente cerrados. | Medir el fondo libre de cada balcón, galería y terraza: ≥ 1.83 m. Comprobar que al menos una parte queda retranqueada dentro de la fachada. Cualquier balcón de 1.20 m falla. | [167][p167] ✔ | 26/12/2026 |
| A-190 | Variedad de alturas de techo (190) | Variar las alturas, sobre todo entre ambientes que se abren uno al otro: 10–12 pies (**≈ 3.0–3.7 m**) en ambientes públicos o de reunión grande; 7–9 pies (**≈ 2.1–2.7 m**) para grupos pequeños; 6–7 pies (**≈ 1.8–2.1 m**) en rincones para una o dos personas. Una casa con una sola altura no logra ser cómoda. | Hacer una tabla ambiente → altura libre. Debe haber al menos tres alturas distintas y la altura debe bajar a medida que el ambiente es más íntimo. Las alturas mínimas legales mandan (ver `02 Normas RNE.md`): el tramo de 1.8–2.1 m solo sirve para nichos o rincones, no para ambientes. | [190][p190] ✔ | 26/12/2026 |
| A-197 | Muros gruesos (197) | Pensar los muros con profundidad real, capaces de contener espacio útil (nichos, asientos, repisas, armarios), y decidir **dónde** van. | Marcar en planta los muros de 40 cm o más con uso (asiento de ventana, librero, clóset). Deben coincidir con los límites entre ambientes y con las fachadas más castigadas por el sol, donde además dan sombra al vidrio (`CL-7`). | [197][p197] ✔ | 26/12/2026 |
| A-198 | Clósets entre ambientes (198) | Poner los clósets en los muros **interiores** entre dos ambientes y entre ambientes y pasillos, donde hace falta aislar el ruido, formando una transición en la puerta. **Nunca en muros exteriores**: se pierde aislamiento acústico y luz. | Cada dormitorio: el clóset debe estar en la pared que comparte con otro dormitorio, con el baño o con el pasillo, no bajo la ventana ni en la fachada. Entre dormitorio principal y dormitorios de hijos debe haber una banda de clósets o baños. | [198][p198] ✔ | 26/12/2026 |

## A2. Sintaxis espacial aplicada a casas

| Código | Qué dice la investigación | Cómo comprobarlo en el plano | Fuente | Consulta |
|---|---|---|---|---|
| SS-0 | **Método.** El plano se convierte en un grafo de accesos; se «justifica» desde el exterior (el exterior abajo, cada ambiente en el nivel que corresponde a su profundidad). Se mide profundidad media, integración y anillos. La casa se entiende como un dispositivo que regula dos relaciones: habitantes entre sí y **habitantes con visitantes**. | Hacer el grafo de la propuesta: un nodo por ambiente (incluidos recibidor, pasillos, escalera, puente, exterior) y una línea por puerta o vano. Calcular para cada nodo la profundidad desde la calle y la profundidad media hacia todos los demás. El generador de planos puede hacerlo automáticamente. | Hillier, Hanson y Graham (1987), reeditado en [Hillier 2025, cap. 11][hillier2025] ✔ | 26/12/2026 |
| SS-1 | En 17 casas rurales de Normandía aparecen dos «genotipos» (maneras de organizar que se repiten bajo formas distintas). En el **primero**, el ambiente de vida diaria donde se cocina y se está (*salle commune*) es **poco profundo, el más integrado de toda la casa, está en todos los anillos** y a la vez une y separa la zona de estar de las zonas de trabajo. Integración media de ese ambiente: 0.47 (más bajo = más integrado) frente a 1.32 en las casas que no siguen el tipo. | En el grafo, el nodo con menor profundidad media debería ser el conjunto cocina-comedor diario-estar familiar. Si el más integrado es un pasillo o el vestíbulo, la casa pertenece al segundo tipo (`SS-2`): hay que decidirlo a propósito. | [Hillier 2025, cap. 11, tabla 11.4][hillier2025] ✔ | 26/12/2026 |
| SS-2 | En el **segundo genotipo** el más integrado es un **espacio de transición** (vestíbulo o corredor). Segrega más los ambientes entre sí, separa con más claridad adentro de afuera y el vestíbulo se vuelve el punto de control por el que hay que pasar para ir de una parte a otra. Las relaciones visuales más fuertes se dan desde el vestíbulo. Los autores lo leen como un modelo más «representativo» (cada ambiente con identidad por separación y control). | Una casa con vestíbulo de doble altura como nodo central es de este tipo. Comprobar que: (a) el vestíbulo conecta directamente con lo social, con la escalera y con la zona de servicio; (b) no obliga a pasar por un ambiente social para llegar a otro; (c) lo que se ve desde él es lo que se quiere mostrar (`SS-5`). | [Hillier 2025, cap. 11][hillier2025] ✔ | 26/12/2026 |
| SS-3 | **Anillos.** En el primer tipo, el ambiente principal está en casi todos los anillos (1.87 anillos por ambiente principal). En el segundo, casi ninguno: el control lo ejerce la transición. Los anillos dan rutas alternativas y evitan que un ambiente sea paso obligado. | Contar anillos en el grafo. Meta mínima: un anillo en la zona social-familiar (coincide con `A-131`) y otro que incluya el exterior (terraza). La zona de dormitorios, en cambio, debe ser en árbol (sin anillos): cada dormitorio es fondo de saco. | [Hillier 2025, cap. 11][hillier2025] ✔ | 26/12/2026 |
| SS-4 | **Interfaz con visitas.** En la casa obrera londinense tradicional había un cuarto «de respeto» junto a la entrada, al frente, casi sin uso diario, **aislado** del resto con puertas cerradas, clósets y la escalera. La vida diaria ocurría al fondo. La casa reformada de clase media hace lo contrario: abre todo, pone la vida diaria a la vista y deja poquísimo «terreno prohibido». Son dos códigos opuestos; no hay uno correcto, pero el plano debe elegir uno con conciencia. | Decidir y anotar el código. Si la familia quiere recibir sin exponer su vida diaria: desde el recibidor, la visita llega a sala y comedor formales y al baño de visitas **sin cruzar** cocina, estar familiar ni escalera a dormitorios; la zona familiar tiene puerta o quiebre. Comprobar que la profundidad de los dormitorios supera en al menos dos pasos a la de la sala. | [Hanson y Hillier 1982][hanson1982] ✔ | 26/12/2026 |
| SS-5 | **Visibilidad.** La visibilidad afina lo que el grafo de accesos fija: dice «de cuánto espacio eres consciente sin moverte». En el primer tipo, desde el ambiente principal se dominan las tres interfaces (con el resto de lo habitable, con el trabajo y con el exterior). En el segundo, el punto de mayor dominio visual es el vestíbulo, justo detrás de la puerta. Una ponencia de 2022 recuerda que en vivienda la continuidad visual entre una zona social y una privada afecta la privacidad aunque no haya paso físico. | Dibujar la isovista desde el umbral con la puerta abierta y desde el centro del recibidor (rayos a 360°, cortados por muros; el vidrio no corta). **No debe incluir**: puertas de dormitorios, interior de baños, lavandería, zona de trabajo de la cocina. **Sí debe incluir**: un remate elegido (patio, espejo de agua, escalera, obra de arte). Repetir desde el puente hacia abajo: desde arriba no deben verse las camas ni las puertas de los baños. | [Hillier 2025, cap. 11][hillier2025] ✔ · [Ponencia 415 del 13.º Simposio de Sintaxis Espacial, 2022][santana2022] ✔ (resumen) | 26/12/2026 |
| SS-6 | **Pisos y subsistemas.** En la casa pareada inglesa (1850–1950) la jerarquía social se construye con tres recursos: división exterior/interior, **uso de los pisos** para separar grupos de ambientes, y subsistemas (social, servicio, privado) agrupados según su valor como lugar de encuentro con visitas. | Colorear el grafo en tres subsistemas: social, servicio, privado. Cada uno debe ser conexo (se recorre sin salir de él) y conectarse con los otros por uno o dos puntos. El segundo piso completo debe ser privado; el puente es el único enlace entre alas. | [Ponencia 387 del 13.º Simposio de Sintaxis Espacial, 2022][burley2022] ✔ (resumen y conclusiones) | 26/12/2026 |
| SS-7 | *Decoding Homes and Houses* (Julienne Hanson, Cambridge University Press, 1998) es la obra de referencia sobre el tema. | No pude abrir el libro ni un resumen fiable de sus resultados sobre cocina y sala. **⚠ NO VERIFICADO.** Lo que aquí se afirma sale de los dos artículos abiertos de las mismas autoras y autores. | — | 26/12/2026 |

## A3. Psicología ambiental e investigación de vivienda

| Código | Qué dice la evidencia | Cómo comprobarlo en el plano | Fuente | Consulta |
|---|---|---|---|---|
| PS-1 | **Perspectiva y refugio.** Teoría de Appleton (*The Experience of Landscape*, 1975). Un metaanálisis de 2016 concluye que la evidencia cuantitativa es **inconsistente**: en estudios de interiores y urbanos la perspectiva sale respaldada, el refugio queda más bien neutro y el «misterio» sale neutro o en contra. Es una heurística razonable, no una ley. | En cada lugar de estar (sofá principal, cabecera de la mesa, escritorio, cama): ¿tiene vista larga (≥ la diagonal del ambiente, mejor hacia el exterior) y la espalda contra muro o mueble alto? Falla el sofá de espaldas a una circulación o a la puerta. | [Appleton, vía Wikipedia][appleton] ✔ · [Dosen y Ostwald 2016][dosen2016] ◐ (solo el resumen en buscador; la web de la revista daba error 503) | 26/12/2026 |
| PS-1b | Hildebrand (*The Wright Space*, 1991) aplica la teoría a las casas de Wright: chimenea en el centro, techo bajo junto a ella, techo que sube hacia los ventanales, aleros profundos, piso principal elevado, ingreso indirecto. | **⚠ NO VERIFICADO**: no pude abrir el libro ni una reseña. Dato de memoria; usar solo como pista. | — | 26/12/2026 |
| PS-2 | **Compresión y expansión.** Experimento en realidad virtual con personas caminando (prepublicación de 2026, **sin revisión por pares**): la altura percibida depende del espacio anterior y no sigue la geometría. Subir la altura en proporción 1.2 se percibe un **12 % de más**; bajarla a 0.8 se percibe un **33 % de menos**. El efecto es asimétrico: lo que más se nota es **pasar de alto a bajo**. | Tabla de alturas a lo largo del recorrido calle → vestíbulo → sala. (a) Antes del vestíbulo de 5.85 m debe haber un tramo claramente más bajo (alero, pórtico, antesala). (b) Los ambientes a los que se pasa **desde** el vestíbulo no deben estar en la altura mínima: se sentirán más bajos de lo que son. Darles altura intermedia. | [Hussein y otros 2026][hussein2026] ✔ | 26/12/2026 |
| PS-3 | **Altura de techo.** Meyers-Levy y Zhu (2007) compararon techos de 10 pies (≈ 3.05 m) y 8 pies (≈ 2.44 m): el alto favorece pensamiento relacional y abstracto, el bajo el detalle; lo explican por asociación con «libertad» frente a «encierro». El efecto desaparece si la altura no se nota. Vartanian y otros (2015, resonancia magnética): los ambientes de techo alto se juzgan más bellos y los cerrados provocan más decisiones de salir. | Techo alto donde se conversa y se recibe; techo más bajo donde se estudia, se trabaja con detalle o se duerme. Coincide con `A-190`. | [Efecto catedral, Wikipedia][catedral] ✔ (fuente secundaria; no abrí los artículos originales) | 26/12/2026 |
| PS-4 | **Doble altura y calor.** Un estudio con mediciones en viviendas del Reino Unido halló diferencias de temperatura entre pisos coherentes con la estratificación (el aire caliente sube) en la zona de la escalera, **también en casas de dos pisos unidas por escalera interior**; los residentes las notaban. Señala que las ventanas grandes al este y oeste sin sombra agravan el sobrecalentamiento. La guía australiana añade: la convección calienta los ambientes altos y la masa térmica del piso alto tarda en enfriarse, lo que molesta para dormir. | (a) En lo más alto del vacío debe haber una salida de aire practicable (ventana alta o linterna con sombra), en la cara de sotavento (N o NE). (b) Entradas de aire bajas en la cara opuesta. (c) Ningún dormitorio abre directamente al vacío sin puerta. (d) El vidrio alto del vacío no mira a NO, O ni SO sin protección exterior (`CL-9`). | [Baborska-Narozny y otros 2016][baborska2016] ✔ · [YourHome, masa térmica][yh-masa] ✔ | 26/12/2026 |
| PS-5 | **Doble altura y ruido.** En casas de planta abierta, el ruido doméstico se propaga entre pisos por la escalera y su hueco, que casi no tienen muebles absorbentes. Paneles absorbentes delgados en muros, techo y contrahuellas de la escalera reducen la propagación; su posición importa. | (a) Las puertas de dormitorios no dan directo al vacío: media un pasillo, una antesala o una banda de clósets (`A-198`). (b) Reservar en el vacío y en la escalera superficies para material absorbente (cielo, un muro alto, baranda maciza). (c) Cocina, lavandería y sala de TV no quedan bajo el vacío frente a los dormitorios. | [Matsuda y otros 2017][matsuda2017] ✔ | 26/12/2026 |
| PS-6 | **Cocina abierta o cerrada.** Dos meses de medición en un departamento con sala-cocina integrada: al cocinar, las partículas finas (PM2.5) llegan también al dormitorio. Respecto de ventilar con ventanas y puertas abiertas, tener solo las puertas interiores abiertas y las ventanas cerradas **sube la concentración 58 % en sala-cocina y 56 % en el dormitorio**; todo cerrado, 29 % y 28 %. | (a) La cocina de diario abierta al estar debe tener ventana practicable al exterior y campana con salida al exterior. (b) Prever una cocina de trabajo cerrable (frituras, olores) con ventilación propia. (c) Entre cocina abierta y vacío de doble altura, una puerta corrediza o mampara: sin ella, el vacío lleva humo y olor al segundo piso. | [Su y otros 2026][su2026] ✔ | 26/12/2026 |
| PS-7 | **Cocina junto al comedor.** Un estudio con diarios familiares (Cornell) reporta que la interacción entre padres e hijos se concentra en la cocina y los lugares donde se come. La evidencia es escasa y de muestras pequeñas. | Comedor diario adyacente a la cocina, sin puerta entre ambos (ver también `A-139`). El comedor formal puede estar aparte, pero con paso de servicio corto desde la cocina. | ◐ Solo resumen en buscador. **⚠ NO VERIFICADO** en la fuente. | 26/12/2026 |
| PS-8 | **Luz de la mañana y sueño.** Revisión sistemática de 45 estudios en adultos: la luz intensa por la mañana (> 1000 lux) se asocia con dormirse y despertar más temprano y con mejor sueño percibido; la luz intensa por la noche lo retrasa y empeora. Limitaciones: métodos dispares y muchos resultados sin efecto. **No hay estudios sobre la orientación de la ventana del dormitorio**: la conclusión «dormitorio al este» es una inferencia. | Dormitorios con ventana en el arco NE–E–SE y con oscurecimiento total posible. Ningún dormitorio con única ventana a NO, O o SO (coincide con la guía australiana: «evitar dormitorios al oeste, se recalientan»). Iluminación artificial nocturna de los dormitorios, tenue y cálida. | [Dautovich y otros 2019][dautovich2019] ✔ · [YourHome, orientación][yh-orient] ✔ | 26/12/2026 |
| PS-9 | **Altura de techo y emoción** (galerías de arte en realidad virtual, 2023): la altura cambia la respuesta emocional. | Descargado como contexto; es sobre galerías, no viviendas. No se deriva comprobación propia. | [Zhang y otros 2023][zhang2023] ✔ (resumen) | 26/12/2026 |

## A4. Precedentes

| Código | Obra y qué hace | Lección comprobable | Fuente | Consulta |
|---|---|---|---|---|
| PR-1 | **Maison La Roche** (Le Corbusier y Pierre Jeanneret, París, 1923–25). El interior se organiza alrededor de un **hall de entrada con vacío**, con **dos escaleras a cada lado** que sirven a una parte «pública» (la galería de pinturas) y a otra privada. Un balconcito avanza sobre el vacío e invita al recorrido («paseo arquitectónico»). El hall no tiene abertura directa al exterior, pero se inunda de luz por un gran paño de vidrio **junto al cual corre la pasarela**. La biblioteca, arriba, domina el vacío. | (a) El vestíbulo alto es el nodo que separa lo público de lo privado: desde él se elige, no se atraviesa. (b) El puente corre **pegado al gran vidrio**: quien entra ve a contraluz a quien cruza, y el vidrio ilumina el vacío. (c) Hay un punto alto y retirado que mira el vacío (balcón, estudio). (d) El hall se ilumina sin exponerse a la calle. | [Fondation Le Corbusier, dossier Maison La Roche][flc] ✔ | 26/12/2026 |
| PR-2 | **Casa Esherick** (Louis Kahn, Filadelfia, 1959–61). Cuatro franjas paralelas de dos pisos que alternan **servidos y sirvientes**. Sala de doble altura. La franja sirviente contigua contiene las dos puertas (delantera y trasera, cada una en un nicho con balcón encima) y la escalera; arriba, **una galería mira a la sala**. La franja extrema reúne cocina, medio baño, lavandería y baño alto: **toda la plomería de la casa**. Nichos profundos con libreros y postigos regulan luz y ventilación. | (a) Pintar de un color todo lo sirviente (baños, cocina de trabajo, lavandería, depósitos, escalera, ascensor, ductos, cuarto de máquinas): deben formar una o dos franjas continuas y superpuestas entre pisos. (b) Los baños del segundo piso caen sobre zonas húmedas del primero. (c) El ingreso está dentro de la franja sirviente y abre lateralmente al espacio alto. | [Margaret Esherick House, Wikipedia][esherick] ✔ | 26/12/2026 |
| PR-3 | **Casa Robie** (Frank Lloyd Wright, Chicago, 1909). Entrada retirada de la fachada, a la que se llega por un recorrido indirecto; planta baja oscura y de techos bajos frente a pisos altos luminosos. Dos «naves» largas: la sur con lo común, la norte con servicio (cocina, vestíbulo, lavandería, cochera), accesible desde afuera. Sala y comedor separados **solo por la chimenea**. Aleros profundos; el piso principal elevado permite ver sin ser visto. | (a) La puerta no se ve de frente desde la calle. (b) Ingreso bajo y sobrio, premio luminoso después. (c) El servicio tiene su propio acceso desde el exterior. (d) Dos ambientes sociales separados por un elemento (chimenea, mueble, escalera), no por un muro con puerta. | [Robie House, Wikipedia][robie] ✔. El término «compresión y liberación» aplicado a esta casa: ◐ (reseña vista en buscador) | 26/12/2026 |
| PR-4 | **Casa Equis** (Barclay & Crousse, La Escondida, Cañete, 2003). Casa de dos niveles en un acantilado de arena. Un **umbral** en el nivel alto marca el paso del desierto a la casa y lleva a un **pequeño patio de ingreso contiguo a la cocina**. El patio se abre al mar a través de la terraza («playa artificial»). Sala y comedor bajo una **losa horizontal que les da sombra**. Dormitorios abajo, excavados en la pendiente, unidos por un corredor con luz cenital. Volumen **macizo y compacto**, tallado, no una envolvente ligera. Fachadas en ocre y color arena, como las construcciones antiguas de la costa, para envejecer mejor con viento y arena. Piscina larga y angosta entre la casa y el horizonte. | (a) Hay un umbral construido (muro, portal, cambio de nivel) antes del patio de ingreso. (b) El patio de ingreso es exterior, protegido, y conecta de inmediato con la cocina. (c) La zona social queda bajo una gran sombra horizontal. (d) Acabados exteriores en tonos tierra. **Ojo:** Cañete es costa con mar que modera el clima; La Joya es desierto interior con noches frías: la lección del volumen macizo vale más aún, la de las grandes aberturas sin cierre, menos. | [Arquitectura Viva, Casa Equis][equis] ✔ | 26/12/2026 |
| PR-5 | **Casa Pachacamac** (Longhi Architects, Pachacamac, 2008). Casa enterrada en un cerro, de piedra, concreto y vidrio; una caja de vidrio sobresale del cerro. | Solo confirmé ubicación, año y materiales en la ficha. La descripción del ingreso y de la luz: **⚠ NO VERIFICADO**. | [ArchDaily, ficha][pachacamac] ◐ | 26/12/2026 |
| PR-6 | **Benavides & Watmough** (Lima). | No encontré una casa suya en desierto con texto de los autores. **⚠ NO VERIFICADO**. | — | 26/12/2026 |
| PR-7 | **Puerta ceremonial muy alta** (pivotante de 4 m o más) en una casa con vestíbulo de doble altura y puente. | No encontré un precedente canónico documentado que reúna las tres cosas. **⚠ NO VERIFICADO**. La puerta pivotante de 4.50 m debe revisarse contra el viento (`CL-10`) y con el fabricante. | — | 26/12/2026 |

---

# PARTE B · Clima de La Joya y diseño bioclimático

## B1. Datos de clima

### Temperatura y lluvia: normales oficiales (SENAMHI, 1981–2010)

Estación La Joya, código 000804, **1,276 msnm**. «Normal» = promedio de 30 años. Leí los valores en las tablas del PDF (págs. 46–48); coinciden con los de `02 Normas RNE.md`, sección 15.3. La media y la amplitud son cálculo propio.

| Mes | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Sep | Oct | Nov | Dic | Año |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Máxima media (°C) | 27.2 | 27.6 | 27.7 | 27.2 | 27.0 | 26.6 | 26.4 | 27.1 | 27.3 | 27.7 | 27.6 | 27.4 | 27.2 |
| Mínima media (°C) | 13.3 | 13.8 | 13.2 | 11.1 | 8.9 | 7.6 | 7.3 | 7.7 | 8.2 | 8.8 | 9.5 | 11.2 | 10.1 |
| Media (°C) | 20.3 | 20.7 | 20.5 | 19.2 | 18.0 | 17.1 | 16.9 | 17.4 | 17.8 | 18.3 | 18.6 | 19.3 | 18.6 |
| **Amplitud día-noche (°C)** | 13.9 | 13.8 | 14.5 | 16.1 | 18.1 | 19.0 | 19.1 | 19.4 | 19.1 | 18.9 | 18.1 | 16.2 | 17.2 |
| Lluvia (mm) | 0.7 | 1.0 | 0.4 | 0.0 | 0.1 | 0.0 | 0.1 | 0.1 | 0.0 | 0.0 | 0.0 | 0.1 | 2.5 |

Fuente: [SENAMHI, Normales climatológicas 1981–2010][senamhi-normales] ✔. Consulta: 26/12/2026.

**Lectura:** el día es casi igual todo el año (26 a 28 °C). Lo que cambia es la noche: 13 °C en verano, 7 °C en invierno. No es un clima de calor extremo, es un clima de **sol extremo y noches frías**.

### Radiación, humedad y viento (modelos; no son estación en tierra)

| Mes | Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Sep | Oct | Nov | Dic | Año |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Radiación global horizontal, NASA POWER (kWh/m² por día) | 6.64 | 5.95 | 6.24 | 6.29 | 5.87 | 5.47 | 5.62 | 6.40 | 7.18 | 7.92 | 8.27 | 7.65 | 6.63 |
| Radiación global horizontal, Global Solar Atlas (kWh/m² al mes) | 229 | 189 | 209 | 190 | 175 | 158 | 168 | 195 | 217 | 248 | 251 | 248 | 2,477 |
| Humedad relativa media, NASA POWER (%) | 68 | 72 | 70 | 63 | 52 | 47 | 45 | 43 | 45 | 48 | 53 | 61 | 56 |
| Humedad relativa media, ERA5 (%) | 67 | 70 | 67 | 62 | 50 | 43 | 39 | 38 | 42 | 45 | 53 | 61 | — |
| Viento medio a 10 m, NASA POWER (m/s) | 3.1 | 3.0 | 2.8 | 2.6 | 2.4 | 2.3 | 2.3 | 2.5 | 2.6 | 2.8 | 2.9 | 3.0 | 2.7 |
| Viento medio a 10 m, ERA5 (m/s) | 2.5 | 2.5 | 2.4 | 2.1 | 1.9 | 1.9 | 1.9 | 2.0 | 2.1 | 2.3 | 2.4 | 2.5 | — |
| **Viento de 13 a 16 h** a 10 m, ERA5 (m/s) | 5.5 | 5.3 | 5.3 | 4.6 | 3.9 | 3.6 | 3.6 | 4.0 | 4.5 | 5.0 | 5.3 | 5.4 | — |
| Dirección de donde viene el viento, NASA POWER (180° = sur, 225° = suroeste) | 205 | 205 | 207 | 202 | 203 | 204 | 209 | 212 | 212 | 209 | 207 | 207 | 207 |

Otros datos de Global Solar Atlas para el punto 16.59° S, 71.92° O (1,277 m): radiación directa normal 2,626 kWh/m² al año; temperatura media 18.9 °C.

Fuentes: [NASA POWER][power] ✔ (promedio 2001–2025, celda de unos 50 km con altitud media de 1,941 m) · [Global Solar Atlas][gsa] ✔ · [Open-Meteo, reanálisis ERA5][openmeteo] ✔ (2015–2024, celda a 1,274 m; cálculo propio guardado en `fuentes/OpenMeteo_ERA5_La_Joya_2015-2024_resumen.csv`). Consulta: 26/12/2026.

### Ciclo diario del viento y de la temperatura (ERA5, promedio 2015–2024)

| Hora local | 0–6 | 8 | 10 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Viento a 10 m (m/s) | 1.1 | 1.2 | 2.4 | 3.7 | 4.4 | 4.9 | 4.9 | 4.5 | 3.7 | 2.8 | 1.4 | 1.1 |
| Temperatura (°C) | 15–16 | 19.3 | 23.4 | 26.2 | 26.4 | 25.8 | 24.8 | 23.2 | 21.3 | 19.5 | 17.7 | 16.7 |

| Franja | De dónde viene el viento (porcentaje de horas) |
|---|---|
| De 11 a 18 h | Sur 42 % · Suroeste 21 % · Sur-suroeste 20 % · Sur-sureste 13 %. **El 96 % viene del arco SSE–SO.** |
| De 21 a 6 h | Flojo (≈ 1.1 m/s) y variable; lo más frecuente, del cuadrante noreste (NNE 10 %, NE 13 %, ENE 11 %). |

**Advertencias sobre estos modelos:**

- El reanálisis **subestima el frío nocturno**: da mínimas de 12.6 °C en julio frente a los 7.3 °C oficiales. Para temperatura manda el SENAMHI.
- ERA5 da 71 mm de lluvia al año frente a los 2.5 mm oficiales: su lluvia no sirve aquí.
- El viento sale de un modelo con celdas de varios kilómetros. El patrón (calma de noche, viento del sur por la tarde) coincide con la norma EM.110, que da dirección S-SO-SE para las zonas desérticas, pero **las rachas, el polvo y la rosa de vientos real de la estación La Joya: ⚠ NO VERIFICADO**. Conviene pedirla al SENAMHI y preguntar a vecinos del condominio.
- El viento a la altura de una persona es menor que a 10 m; NASA POWER da 2.1 m/s de media a 2 m.

### Valores observados recientes en la estación La Joya (boletines agroclimáticos del SENAMHI)

| Periodo | Máxima media (°C) | Mínima media (°C) | Lluvia (mm) | Media (°C) | Boletín |
|---|---|---|---|---|---|
| 08/07/2023 – 29/09/2023 | 28.5 | 8.2 | 0.0 | 18.3 | Oct. 2023 |
| 26/07/2025 – 01/10/2025 | 27.2 | 8.3 | 0.0 | 17.7 | Nov. 2025 |
| 14/10/2025 – 10/11/2025 | 28.0 | 9.3 | 0.0 | 18.6 | Nov. 2025 |
| 16/01/2026 – 06/02/2026 | 26.8 | 15.4 | 7.2 | 21.1 | Mar. 2026 |
| 17/02/2026 – 04/03/2026 | 27.9 | 15.5 | 6.5 | 21.7 | Mar. 2026 |
| Fila del boletín de abril de 2026 | 26.8 | 9.9 | 0.5 | 18.4 | Abr. 2026 |

Fuente: [SENAMHI, boletines 04005SENA-49, 64, 69 y 70][senamhi-boletines] ✔ (cuadros de fenología de la estación MAP La Joya; los periodos son los de cada fase de cultivo). Confirman la normal: días de 27–28 °C y noches de 8–9 °C en la temporada seca. Consulta: 26/12/2026.

### Radiación ultravioleta

El índice UV de NASA POWER es un promedio diario y no sirve para el mediodía. Notas de prensa que citan al SENAMHI reportan para la región Arequipa índices de **15 a 17 («extremo»)** en primavera y verano. ◐ Visto en buscador, no abrí el boletín: **⚠ NO VERIFICADO** para La Joya en particular.

### Zona climática según las fuentes peruanas

| Fuente | Dónde cae La Joya | Comentario |
|---|---|---|
| Norma EM.110, Anexo 1 (A) | Provincia de Arequipa → **zona 4 Mesoandino** | La tabla va por provincia y la ciudad de Arequipa está a unos 2,300 m. No describe La Joya. El numeral 6.2 permite cambiar de zona con sustento del SENAMHI. |
| Norma EM.110, Anexo 1 (B) | Por características se parece a la **zona 2 Desértico** (400–2000 msnm, viento S-SO-SE, radiación 5 a 7 kWh/m²) | No calza del todo: la zona 2 supone 24 °C de media y La Joya tiene 18.6 °C. |
| Wieser (PUCP), zonificación para diseño | Entre la **zona 3 Desértico** (hasta 1000 msnm; amplitud 12–18 °C; máximas 30–35 °C; lluvia casi nula; viento del sur de 3 a 6 m/s) y la **zona 4 Continental templado** (1000–2300 msnm) | Por altitud le toca la 4; por sequedad, lluvia y amplitud se comporta como la 3 con días menos calurosos. |

Fuentes: [EM.110][em110] ✔ (leída en la copia de `fuentes/`) · [Wieser 2011][wieser] ✔. Consulta: 26/12/2026.

## B2. Recorrido del sol a 16.5° S y sombra que pide cada fachada

Cálculo propio por geometría solar (latitud −16.5°, hora solar). El mediodía solar cae en promedio hacia las 11:48 del reloj (entre 11:30 y 12:05 según la época del año), porque La Joya está 3° al este del meridiano de la hora peruana. No es dato de una fuente: es trigonometría, y cualquier programa de asoleamiento debe dar lo mismo.

| Fecha | Altura del sol al mediodía | Por dónde pasa | Sale por (acimut) |
|---|---|---|---|
| 21 de diciembre (verano) | 83° | **Sur**, casi vertical | 114° (este-sureste) |
| 21 de marzo y 23 de septiembre | 73.5° | Norte | 90° (este) |
| 21 de junio (invierno) | 50° | Norte | 65° (este-noreste) |

Horas de sol directo sobre cada fachada y relación de alero necesaria para sombrear **todo** el vidrio (vuelo ÷ altura a sombrear):

| Fachada | 21 dic (verano) | Equinoccios | 21 jun (invierno) | Qué significa |
|---|---|---|---|---|
| **Norte** | Sin sol directo | Todo el día; relación 0.30 constante | Todo el día; 0.84 al mediodía, 1.11 a las 9 h y 15 h | La más fácil: un alero de 0.30–0.45 tapa de septiembre a marzo y deja entrar el sol de invierno. |
| **Noreste** | Amanecer a 11:15. Relación 0.43 a las 9 h, 0.24 a las 10 h | Amanecer a 13:00. 0.95 a las 9 h, 0.64 a las 10 h, 0.41 a las 11 h | Amanecer a 14:30. 1.69 a las 9 h, 1.16 a las 10 h, 0.84 a las 11 h | Sol de mañana, con aire fresco (15–23 °C). Un alero de 0.5 la libera desde las 9–10 h en verano y deja pasar el sol de invierno. **Buena cara.** |
| **Noroeste** | 12:45 al ocaso. 0.24 a las 14 h, 0.43 a las 15 h, 0.70 a las 16 h, 1.19 a las 17 h. El sol llega muy de costado (62–68° respecto de la perpendicular) | 11:00 al ocaso. 0.41 a las 13 h, 0.64 a las 14 h, 0.95 a las 15 h, 1.49 a las 16 h. El sol llega casi de frente | 9:30 al ocaso. 0.84 a las 13 h, 1.16 a las 14 h, 1.69 a las 15 h. De frente y bajo | **La cara difícil**: sol de tarde todo el año, a la hora de más calor y de más viento. El alero solo no alcanza después de las 15 h: hace falta pérgola profunda más elementos verticales o regulables. En verano las lamas verticales funcionan muy bien (sol rasante). |
| **Oeste** | 12:15 al ocaso. 0.52 a las 14 h, 0.88 a las 15 h, 1.44 a las 16 h | Parecido | Parecido | La peor orientación clásica. El lote no la tiene pura, pero NO y SO se reparten su problema. |
| **Suroeste** | 11:30 al ocaso. 0.50 a las 14 h, 0.81 a las 15 h, 1.34 a las 16 h; sol casi de frente (16–28°) | 13:15 al ocaso. 0.53 a las 15 h, 1.07 a las 16 h | Solo desde las 14:45, rasante | **La peor cara en verano**: sol bajo y frontal toda la tarde, justo en los meses más cálidos. Vidrio mínimo; si lo hay, celosía o lama vertical. |
| **Sureste** | Amanecer a 12:30. 0.81 a las 9 h, 0.50 a las 10 h | Amanecer a 10:45. 0.53 a las 9 h | Amanecer a 9:15 | Sol solo de mañana y sobre todo en verano. Cara amable para vidrio grande, pero **fría en invierno** (casi sin sol). |
| **Sur** | Todo el día, muy alto: 0.27 de 9 a 15 h | Sin sol | Sin sol | Un alero pequeño (0.3) basta. Luz pareja sin deslumbrar. Fría en invierno. |
| **Este** | Amanecer a 11:45. 0.88 a las 9 h, 0.52 a las 10 h | 1.04 a las 9 h, 0.60 a las 10 h | 1.27 a las 9 h, 0.71 a las 10 h | Sol de mañana todo el año. |

**Ángulos oficiales de la norma peruana** (EM.110, Anexo 7 informativo, Tabla 24, fila de 16° de latitud sur; protección pensada para el tramo de 9 a 15 h y promediada):

| Orientación | Norte | Noreste | Este | Sureste | Sur | Suroeste | Oeste | Noroeste |
|---|---|---|---|---|---|---|---|---|
| Ángulo de diseño | 42° | 46° ⚠ | 39° | 62° | 74° | 71° | 48° | 52° |
| Relación de alero equivalente, `1 ÷ tan(ángulo)` | 1.11 | 0.97 | 1.23 | 0.53 | 0.29 | 0.34 | 0.90 | 0.78 |

- ⚠ La tabla del PDF rotula dos bloques como «NOROESTE» (52° y 46°). Por simetría, el de 46° debe ser NORESTE; lo señaló también `02 Normas RNE.md`. Confirmar con otra edición de la norma.
- La segunda fila es interpretación mía: la norma da el ángulo y un gráfico de ejemplo, no la relación. Leo el ángulo como ángulo vertical de sombra (coincide con mi cálculo: fachada norte, 21 de junio, 9 h → 42°). **Si se aplica la norma al pie de la letra, la fachada norte pediría un alero de 1.11 veces la altura**: protege también en invierno, cuando en La Joya el sol de la mañana conviene. Por eso propongo 0.30–0.50 en N y NE y reservar los vuelos grandes para NO.

Fuente: [EM.110, Anexo 7][em110] ✔. Consulta: 26/12/2026.

## B3. Criterios bioclimáticos

La guía más completa que encontré abierta para el hemisferio sur es *Your Home*, del Gobierno de Australia. La cito para criterios generales; sus zonas climáticas son australianas, así que la uso solo donde habla de climas «cálidos secos» con amplitud térmica alta, que es el caso. Las fuentes peruanas (EM.110, Wieser) mandan donde dicen algo.

| Código | Qué dice | Cómo comprobarlo en el plano | Fuente | Consulta |
|---|---|---|---|---|
| CL-1 | **Estrategias por zona (Wieser, PUCP).** Escala: 2 imprescindible, 1 recomendable, 0 indistinto, −1 no recomendable, −2 peligroso. **Desértico:** captación solar −2; ganancias internas −1; protección de vientos 1; **inercia térmica 2**; ventilación diurna −1; **ventilación nocturna 2**; **refrigeración evaporativa 2**; **control de radiación 2**. **Continental templado:** captación solar −1 en verano y 1 en invierno; ganancias internas 1; protección de vientos 1; **inercia térmica 2**; ventilación diurna −1; ventilación nocturna 1; evaporativa 1; control de radiación 1. | Lo común a las dos zonas es la regla para La Joya: casa **pesada**, **sombreada**, **cerrada al aire de la tarde**, **abierta al aire de la noche**, con agua y vegetación cerca, y con sol entrando solo en invierno. Revisar el plano contra cada una de las ocho estrategias. | [Wieser 2011, tabla III.a][wieser] ✔ | 26/12/2026 |
| CL-2 | **Masa térmica.** Guía australiana: construcción de masa alta (losa sobre terreno y muros pesados) es deseable cuando la amplitud diaria supera **10 °C**; entre 6 y 10 °C, masa moderada; con 6 °C o menos, construcción ligera. La Joya tiene **13.8 a 19.4 °C**. Medición en módulos de prueba en Arequipa ciudad (1 al 10 de febrero de 2017): con oscilación exterior de 14.6 °C, un muro de sillar a soga (grueso) dejó la interior en 5.9 °C (amortigua 60 %); sillar de canto (delgado), 9.7 °C (34 %); adobe, 7.9 °C (46 %); ladrillo, 6.7 °C (54 %); el módulo de bloqueta de concreto osciló 15.7 °C, **más que el exterior**. | (a) Muros exteriores e interiores pesados (concreto, ladrillo macizo, piedra); nada de tabiques ligeros en fachada. (b) Losa de piso expuesta (sin alfombra) en los ambientes de la cara norte. (c) La masa debe quedar **a la sombra en verano**. (d) En el segundo piso, cuidado con masa que reciba sol directo: tarda en enfriarse y molesta para dormir. | [YourHome, masa térmica][yh-masa] ✔ · [Herrera-Sosa y otros 2020][herrera2020] ✔ | 26/12/2026 |
| CL-3 | **Ventilación nocturna.** El aire frío de la noche es una fuente fiable de enfriamiento donde la amplitud supera 6–8 °C; las ventanas practicables de piso a techo son ideales. Wieser: necesita inercia térmica, aberturas fáciles de manejar o automatizables, y que el aire no caiga sobre quien duerme: ventilación alta y cruzada, mejor con salida cenital. En La Joya el viento de noche es muy flojo (≈ 1 m/s) y variable. | (a) Cada ambiente principal con aberturas practicables en **dos caras opuestas** o con salida alta. (b) Como de noche casi no hay viento, la casa debe ventilar por **efecto chimenea**: entradas bajas y una salida alta en el vacío de doble altura. (c) Aberturas nocturnas seguras (rejilla, celosía, ventana alta) para poder dejarlas abiertas. (d) En invierno (mínimas de 7–9 °C) no se ventila de noche: los cierres deben ser herméticos (`02 Normas RNE.md`, criterio 15.17). | [YourHome, enfriamiento pasivo][yh-cool] ✔ · [Wieser 2011][wieser] ✔ | 26/12/2026 |
| CL-4 | **Orientación de la zona de estar.** Guía australiana: lo ideal es el norte solar; se admite hasta **15° al oeste y 20–25° al este** del norte. En clima cálido seco con invierno fresco, equilibrar sol de invierno y sombra de verano con estar al norte. Reducir vidrio al este y, sobre todo, al oeste. | Las caras del lote están a unos 45° del norte: **ninguna entra en el rango**. Consecuencias: (a) el estar principal va en la **esquina norte**, con vidrio a NE y a NO, lo que además cumple `A-159`; (b) si hay que elegir una sola cara, **NE antes que NO** (se pasa 45° hacia el este, del lado tolerante, y recibe el sol con aire fresco); (c) el vidrio NO lleva la protección de `CL-7`. Falla un estar con su único ventanal al SO o al SE. | [YourHome, orientación][yh-orient] ✔ + cálculo B2 | 26/12/2026 |
| CL-5 | **Dormitorios.** «Evitar dormitorios al oeste: se recalientan y cuesta dormir». Sumado a `A-138` y `PS-8`. | Dormitorios en caras NE o SE. Dormitorio principal: NE (sol de mañana todo el año, cálido en invierno). Ningún dormitorio con ventana principal a NO o SO. Un dormitorio a SE es fresco en verano y **frío en invierno** (casi sin sol de mayo a agosto): necesita buen aislamiento y, si se puede, una segunda ventana a NE. | [YourHome, orientación][yh-orient] ✔ + cálculo B2 | 26/12/2026 |
| CL-6 | **Colchón de servicios.** Ubicar lavandería, baños y cochera en el lado sur u oeste como amortiguador. | En este lote, la franja sirviente (`PR-2`) va en la cara **SO**: es la de peor sol de verano y la de barlovento del viento de la tarde, con polvo. Cochera, depósitos, lavandería, baños, escalera de servicio, cuarto de máquinas: ahí. Comprobar que ningún ambiente de estar tiene su fachada principal al SO. | [YourHome, orientación][yh-orient] ✔ + sección B1 | 26/12/2026 |
| CL-7 | **Tipo de sombra por orientación.** Norte: parasol horizontal fijo o regulable sobre la ventana, **que sobresalga a cada lado lo mismo que vuela**. Este y oeste: lamas verticales fijas o regulables, galerías profundas o pérgolas con enredadera; el sol bajo es difícil de tapar con elementos fijos; lo óptimo es sombra **vertical regulable exterior**. Noreste y noroeste: sombra regulable o pérgolas, porque reciben sol alto y bajo en el mismo día. Sureste y suroeste: vegetación (perenne en clima cálido). Clima cálido seco: sombrear todas las aberturas donde no haga falta calefacción; donde sí haga falta, sombra solar pasiva al norte y pantallas regulables o aleros profundos a este y oeste. | Para **cada ventana**, anotar: cara, altura del vidrio, vuelo del elemento superior, relación = vuelo ÷ altura. Metas propuestas (cálculo B2): **N y NE**: 0.30–0.50, fijo. **NO**: pérgola o galería de relación ≥ 0.8 (tapa hasta las 16 h en verano y las 14:30 en equinoccio) **más** lamas verticales, celosía o cortina exterior para el sol de las 16 a 18 h. **SO**: vidrio mínimo; si lo hay, celosía o lamas verticales y árboles. **SE y S**: 0.30–0.50. El parasol debe prolongarse a los lados. Falla cualquier paño de vidrio a NO o SO sin protección exterior. | [YourHome, sombras][yh-sombra] ✔ · [EM.110, Anexo 7][em110] ✔ + cálculo B2 | 26/12/2026 |
| CL-8 | **Regla del 45 % y su ajuste.** Para latitudes de 27.5° S o más al sur, el alero al norte debe volar el 45 % de la altura entre el alféizar y el alero. Al acercarse al trópico se aumenta gradualmente: hasta **50 %** en climas cálidos secos con algo de calefacción. La distancia entre el dintel del vidrio y la cara inferior del alero debe ser al menos el **30 %** de la altura, para no dejar en sombra permanente la parte alta del vidrio. Lamas horizontales fijas: separación igual al 75 % de su ancho. | En corte, para ventanas al N y NE: vuelo ≈ 0.45–0.50 × altura (alféizar → alero), y dintel separado del alero. La Joya está más al norte que el rango para el que se escribió la regla, y aquí el sol de verano pasa por el sur: usarla como orden de magnitud y afinar con el cálculo B2. | [YourHome, sombras][yh-sombra] ✔ | 26/12/2026 |
| CL-9 | **Vidrio.** Por las ventanas puede entrar hasta el 87 % del calor que gana una casa y perderse hasta el 40 % del que se quiere conservar. Una ventana al oeste en tarde de verano recibe el sol casi de frente. La ganancia solar de invierno debe venir solo del vidrio al norte; el del este, sur y oeste, totalmente sombreado o con vidrio de muy bajo factor solar. Vidrio al norte para calefacción pasiva: **10–25 % del área de piso con masa térmica expuesta** del ambiente. Un vidrio en el techo recibe **casi el doble** de calor que una ventana al oeste sin protección de igual área. | (a) Tabla de vidrio por fachada: m² y porcentaje. La mayor parte al N/NE; lo menos al SO. (b) El gran paño del vestíbulo de 5.85 m: si mira a NO o SO necesitaría un vuelo de 0.78 × 5.85 ≈ **4.6 m** para cumplir el ángulo de la norma: inviable solo con alero. O se orienta a NE, SE o S, o lleva parasol vertical o celosía exterior en toda su altura. (c) Ningún lucernario sobre el vacío sin sombra exterior. (d) Porcentaje máximo de vidrio por fachada en norma peruana: no lo encontré. **⚠ NO VERIFICADO.** | [YourHome, vidrio][yh-vidrio] ✔ · [YourHome, orientación][yh-orient] ✔ · [YourHome, sombras][yh-sombra] ✔ | 26/12/2026 |
| CL-10 | **Viento.** De 13 a 16 h sopla del sur y suroeste a 3.6–5.5 m/s (a 10 m de altura); de noche hay calma. Wieser: protección de vientos recomendable, con hermeticidad, vanos pequeños a barlovento, **esclusas en las puertas al exterior**, barreras (muros, vegetación tupida) y orientación de las puertas según el viento dominante. Ventilación diurna: no recomendable. | (a) La fachada SO y la esquina sur: cerradas, con vanos pequeños. (b) La puerta principal: comprobar su acimut. Si mira a NO (Calle P), el viento de la tarde le llega de costado; aun así, una hoja pivotante de 4.50 m es una vela: necesita vestíbulo que haga de esclusa (segunda puerta o quiebre) y un muro o volumen que la cubra por el lado SO. (c) Terrazas con muro o volumen al S y SO. (d) Durante la tarde la casa se cierra; no depender de ventilación cruzada diurna. | Sección B1 (ERA5, NASA POWER) ✔ · [Wieser 2011][wieser] ✔ · [EM.110, Anexo 1 (B)][em110] ✔ | 26/12/2026 |
| CL-11 | **Piscina.** La evaporación depende de la temperatura del agua y del aire, la humedad y la velocidad del viento. Un cortavientos (vegetación, muros de piedra, cercos) reduce la evaporación; la sombra mantiene el agua más fresca y también la reduce. Las caídas de agua y chorros la aumentan. Una piscina descubierta de 46 m² pierde entre 45 y 117 m³ de agua al año según el clima; un cobertor sólido corta la evaporación en más de 90 %. Con 38–50 % de humedad de mayo a noviembre y viento todas las tardes, en La Joya la evaporación será alta. | (a) Piscina al **norte o noreste del volumen** de la casa: a sotavento del viento de la tarde y del lado del sol (`A-105`, `A-161`). (b) Muro, volumen o seto denso al S y SO de la piscina, a una distancia que no le quite el sol. (c) Parte de la terraza con sombra (el UV es extremo). (d) Prever cobertor. (e) No ponerla en el corredor entre dos volúmenes alineado con el viento S-SO: ahí el viento se acelera. | [EPA WaterSense, guía de piscinas exteriores 2022][epa] ✔. La cifra «un viento de 7 mph triplica la pérdida de calor» (NREL/DOE): ◐ vista en buscador, **⚠ NO VERIFICADO**. | 26/12/2026 |
| CL-12 | **Patios y agua.** Clima cálido seco: poner un **patio sombreado junto a la zona de estar** como pozo de aire fresco; los patios altos, angostos y con mucha vegetación funcionan mejor cuando **la propia casa les da sombra**. Usar vegetación en vez de pavimento para bajar el calor reflejado. La evaporación enfría cuando la humedad es de 70 % o menos (Wieser da el mismo umbral); las superficies de agua grandes junto a puertas y ventanas preenfrían el aire que entra; las pequeñas casi no se notan. Wieser añade que las masas de agua ayudan a la inercia térmica. | (a) El espejo de agua de ingreso sirve al clima si: está a la **sombra** buena parte del día (si no, se calienta y evapora sin provecho), tiene superficie generosa y queda **en el camino del aire** hacia el vestíbulo. (b) Debe existir al menos un patio que la casa sombrea, contiguo al estar, con plantas. (c) El piso exterior junto a los ventanales N/NO no debe ser claro y liso (deslumbra y refleja calor): jardín, grava oscura o madera. | [YourHome, sombras][yh-sombra] ✔ · [YourHome, enfriamiento pasivo][yh-cool] ✔ · [Wieser 2011][wieser] ✔ | 26/12/2026 |
| CL-13 | **Techo.** Con 2,477 kWh/m² al año sobre el plano horizontal y sol casi vertical en verano, el techo es la superficie que más radiación recibe. EM.110: transmitancia máxima del techo 2.20–2.21 W/m² K en las zonas 1, 2 y 4. Wieser: doble piel en techos o muros para proteger las superficies exteriores. | El último techo debe tener aislamiento o cámara ventilada, y color claro. Los ambientes del segundo piso bajo losa directa (dormitorios) son los más expuestos: comprobar que el corte muestra aislamiento. Ver `02 Normas RNE.md`, criterios 13.14 y 15.7–15.10. | [Global Solar Atlas][gsa] ✔ · [EM.110, tabla 2][em110] ✔ · [Wieser 2011][wieser] ✔ | 26/12/2026 |
| CL-14 | **Invierno.** La mínima normal baja de 12 °C de abril a diciembre y llega a 7 °C. Wieser, zona continental templada: captación solar recomendable en invierno. Guía australiana: el sol de invierno debe llegar a la masa térmica (piso) por vidrio al norte. | (a) En corte, con el sol de junio (50° al mediodía, por el norte), el rayo debe entrar por las ventanas N, NE y NO y caer sobre piso macizo. (b) Los aleros de N y NE no deben pasar de 0.5 para no tapar ese sol. (c) Los dormitorios deben poder cerrarse herméticamente y no dar al vacío. | [SENAMHI, normales][senamhi-normales] ✔ · [Wieser 2011][wieser] ✔ · [YourHome, masa térmica][yh-masa] ✔ | 26/12/2026 |
| CL-15 | **Sol sobre las personas.** Wieser: la radiación directa prolongada sobre las personas debe evitarse siempre, aun en climas fríos. Índices UV reportados para Arequipa: 15–17 (◐). | Todo lugar exterior de permanencia (terraza, comedor exterior, borde de piscina, juegos de niños, recorrido de ingreso) con sombra: pérgola, árbol o alero. El recorrido calle → puerta también. | [Wieser 2011][wieser] ✔ · UV ◐ | 26/12/2026 |
| CL-16 | **Forma.** Wieser: la compacidad ayuda a la inercia térmica; menos área expuesta, menos intercambio. Pero `A-159` pide quiebres para dar luz por dos lados. | Calcular área de fachada más techo dividida entre área techada. Dos alas con patio exponen más superficie que un bloque: se compensa con muros pesados, sombra y con que las alas **se den sombra entre sí** y al patio. Comprobar a qué hora la sombra de un ala cae sobre el patio y sobre la otra. | [Wieser 2011][wieser] ✔ | 26/12/2026 |
| CL-17 | **Color y polvo.** Lección de Casa Equis: tonos ocre y arena para que el viento y la arena no envejezcan la fachada. | Paleta exterior en tonos tierra en las caras S y SO (barlovento). Evitar blanco puro y vidrio a ras en esas caras. El techo sí conviene claro (`CL-13`). | [Arquitectura Viva, Casa Equis][equis] ✔ | 26/12/2026 |

---

# C. Tensiones entre criterios (para decidir a conciencia)

| Tensión | Cómo resolverla |
|---|---|
| `A-131` (circular por los ambientes, en anillo) contra `SS-4` y `SS-5` (no exponer la vida diaria a las visitas) | El anillo va dentro de la zona social-familiar; la zona privada es en árbol. El recibidor es el filtro. |
| `A-139` (cocina abierta en el corazón) contra `PS-6` (humo y olor) y `PS-5` (ruido hacia el vacío) | Cocina de diario abierta con ventana propia y campana, más cocina de trabajo cerrable. Mampara entre cocina y vacío. |
| `A-105` (exterior al sol) contra desierto con UV extremo (`CL-15`) | Exterior al norte, pero con pérgola y árboles. El propio patrón exceptúa el desierto. |
| `A-159` (quiebres para luz por dos lados) contra `CL-16` (compacidad) | Dos alas pesadas que se sombrean mutuamente; no más quiebres de los necesarios. |
| Vestíbulo de doble altura con gran vidrio contra `CL-9` y `PS-4` | Vidrio alto hacia NE, SE o S, o con parasol vertical exterior; salida de aire arriba. |
| EM.110 (alero norte de 1.11) contra `CL-14` (sol de invierno) | Alero norte de 0.30–0.50: La Joya necesita ese sol de mayo a septiembre. Decisión del arquitecto. |
| `A-190` (rincones de 1.8–2.1 m) contra altura mínima reglamentaria | Solo en nichos y asientos de ventana, no en ambientes. Ver `02 Normas RNE.md`. |

# D. Comprobaciones que el generador de planos puede calcular

1. Acimut de cada fachada y de cada ventana a partir del giro del lote (norte a 42.3° de la vertical del plano).
2. Relación de alero de cada ventana y comparación con las metas de `CL-7`.
3. Metros cuadrados y porcentaje de vidrio por fachada (`CL-9`).
4. Número de lados con ventana de cada ambiente (`A-159`).
5. Grafo de accesos: profundidad desde la calle, profundidad media, ambiente más integrado, anillos (`SS-0` a `SS-3`).
6. Isovista desde el umbral y desde el recibidor; lista de puertas que caen dentro (`SS-5`).
7. Fondo libre de balcones y terrazas (`A-167`).
8. Tabla de alturas por ambiente y secuencia a lo largo del recorrido de ingreso (`A-190`, `PS-2`).
9. Franja sirviente: continuidad y superposición de zonas húmedas entre pisos (`PR-2`).
10. Posición de piscina y terraza respecto del volumen y del arco de viento 160°–225° (`CL-10`, `CL-11`).

# E. Lo que no pude confirmar

- Rosa de vientos, rachas y polvo de la estación La Joya (solo modelos). **⚠ NO VERIFICADO.**
- Altitud y coordenadas exactas del lote (la estación está a 1,276 m).
- Índice UV medido en La Joya.
- Segundo bloque «NOROESTE» de la Tabla 24 de EM.110 (se leyó como NORESTE).
- *Decoding Homes and Houses* (Hanson, 1998) y *The Wright Space* (Hildebrand, 1991): no abiertos.
- Texto completo de Dosen y Ostwald (2016): la web de la revista devolvía error; solo resumen.
- Artículos originales de Meyers-Levy y Zhu (2007) y Vartanian y otros (2015): solo vía Wikipedia.
- Estudio de Cornell sobre cocina e interacción familiar: solo resumen.
- Cifra de NREL/DOE sobre viento y pérdida de calor de la piscina.
- Descripciones de autor de Casa Pachacamac (Longhi) y de obras de Benavides & Watmough; precedente de puerta pivotante monumental.
- Guía de estrategias de diseño bioclimático del Ministerio de Educación (2023) y tesis de la UPV sobre tipologías de vivienda de Arequipa por zona climática: existen, pero sus repositorios bloquearon la descarga automática. Enlaces: [MINEDU 2023][minedu2023] · [Aguilar, UPV][aguilar]. Conviene bajarlas a mano.
- Artículo de Zúñiga y otros (2023) sobre la masa térmica del Hospital Goyeneche: el servidor de Redalyc no respondió.
- Porcentaje máximo de vidrio por fachada en norma peruana.

# F. Fuentes

Todas consultadas el 26/12/2026. Entre paréntesis, el archivo guardado en `investigacion/fuentes/`.

**Teoría de distribución**

- Alexander, C. y otros (1977). *A Pattern Language*. Oxford University Press. Índice oficial: [patternlanguage.com][apl-indice]. Patrón 159 completo: [patternlanguage.com][apl159]. Enunciados por patrón: [urbigenous.net][apl-urb]. No se descargó (obra con derechos).
- Hillier, B., Hanson, J. y Graham, H. (1987). «Ideas are in things: an application of the space syntax method to discovering house genotypes». *Environment and Planning B* 14, 363–385. Reeditado en Vaughan, Peponis y Dalton (eds.) (2025), *Space Syntax: Selected papers by Bill Hillier*, UCL Press, cap. 11, licencia CC BY-NC-ND 4.0. [Enlace][hillier2025] (`Hillier_2025_Space_Syntax_Selected_papers_UCLPress_CC-BY-NC-ND.pdf`).
- Hanson, J. y Hillier, B. (1982). «Domestic space organisation: two contemporary space-codes compared». *Architecture & Behaviour* 2, 5–25. [Enlace][hanson1982] (`Hanson_Hillier_1982_Domestic_space_organisation_two_space_codes.pdf`).
- «Domestic decryption: a longitudinal configurational analysis of social hierarchy in semi-detached houses» (2022). 13th Space Syntax Symposium, Bergen, ponencia 387 (archivo `387burley.pdf`; los nombres de los autores no se pueden extraer del PDF, «Burley» sale del nombre del archivo). [Enlace][burley2022] (`SSS13_2022_387_Domestic_decryption_semi-detached_houses.pdf`).
- «What are you looking at? Technique for analysing visual connectivity between different spaces» (2022). 13th Space Syntax Symposium, Bergen, ponencia 415 (archivo `415santana.pdf`; mismo problema con los autores). [Enlace][santana2022] (`SSS13_2022_415_Santana_visual_connectivity_domestic.pdf`).

**Psicología ambiental y vivienda**

- Hussein, A. K. y otros (2026). «Spatial Perception in Architectural Transitions: a psychometric study of the Compression-Expansion effect in ceiling-height». PsyArXiv, CC BY 4.0. [Enlace][hussein2026] (`Hussein_2026_Compression-Expansion_ceiling_height_CC-BY.pdf`).
- Zhang, Z. y otros (2023). «Uncovering the connection between ceiling height and emotional reactions in art galleries…». *Frontiers in Psychology* 14:1284556, CC BY. [Enlace][zhang2023] (`Zhang_2023_Ceiling_height_emotional_reactions_CC-BY.pdf`).
- Dosen, A. S. y Ostwald, M. J. (2016). «Evidence for prospect-refuge theory: a meta-analysis of the findings of environmental preference research». *City, Territory and Architecture* 3:4, CC BY. [Enlace][dosen2016]. No descargado.
- Baborska-Narozny, M., Stevenson, F. y Chatterton, P. (2016). «Temperature in housing: stratification and contextual factors». *Proc. ICE – Engineering Sustainability* 169(4), 125–137. Versión aceptada en White Rose. [Enlace][baborska2016] (`Baborska-Narozny_2016_Temperature_in_housing_stratification.pdf`).
- Matsuda, T. y otros (2017). «Experimental Study on Use of Sound Absorption Treatment for Reduction of Environmental Sound Propagation and Reverberation in Staircases: A Case Study in Housing». *Buildings* 7(1), 14, CC BY. [Enlace][matsuda2017] (`Matsuda_2017_Sound_absorption_staircases_open-plan_housing_CC-BY.pdf`).
- Su, Y. y otros (2026). «Natural ventilation reduces cooking-related PM2.5 peaks indoors». *ACS ES&T Air* 3(2), 590–599, CC BY. [Enlace][su2026] (`Su_2026_Natural_ventilation_cooking_PM25_CC-BY.pdf`).
- Dautovich, N. D. y otros (2019). «A systematic review of the amount and timing of light in association with objective and subjective sleep outcomes in community-dwelling adults». *Sleep Health* 5(1), 31–48. [PMC6814154][dautovich2019]. No descargado.
- Wikipedia: [Cathedral effect][catedral] · [Jay Appleton][appleton].

**Precedentes**

- Fondation Le Corbusier. Dossier pedagógico de la Maison La Roche. [Enlace][flc] (`FLC_Maison_La_Roche_dossier_2049_5528.pdf`).
- Wikipedia: [Margaret Esherick House][esherick] · [Robie House][robie].
- Arquitectura Viva. «Casa Equis, Cañete». [Enlace][equis].
- ArchDaily. «Pachacamac House / Longhi Architects». [Enlace][pachacamac].

**Clima y diseño bioclimático**

- SENAMHI. «Normales climatológicas 1981–2010 de la precipitación, temperatura máxima y temperatura mínima del aire», V0.5, págs. 46–48. [Enlace][senamhi-normales] (`SENAMHI Normales climatologicas 1981-2010 - extracto estacion La Joya (portada y pp. 46-48).pdf`, guardado por la investigación de normas).
- SENAMHI, Dirección Zonal 6. Boletines agroclimáticos de Arequipa 04005SENA-49 (oct. 2023), 64 (nov. 2025), 69 (mar. 2026) y 70 (abr. 2026). Dirección: `https://www.senamhi.gob.pe/load/file/04005SENA-NN.pdf`, con NN = 49, 64, 69 o 70. [Enlace al n.º 70][senamhi-boletines] (`SENAMHI_boletin_Arequipa_04005SENA-49_oct2023.pdf`, `…-64_nov2025.pdf`, `…-69_mar2026.pdf`, `…-70_abr2026.pdf`).
- Ministerio de Vivienda. Norma EM.110 «Confort térmico y lumínico con eficiencia energética» del RNE. [Enlace][em110] (`EM.110 Confort termico y luminico.pdf`).
- Wieser Rey, M. (2011). *Consideraciones bioclimáticas en el diseño arquitectónico: el caso peruano*. Cuadernos de Arquitectura y Ciudad 14, PUCP. [Enlace][wieser] (`Wieser_PUCP_Cuadernos14_Consideraciones_bioclimaticas_Peru.pdf`).
- Herrera-Sosa, L. C., Villena-Montalvo, E. E. y Rodríguez-Neira, K. R. (2020). «Evaluación del desempeño térmico del sillar (ignimbrita) de Arequipa, Perú». *Revista de Arquitectura (Bogotá)* 22(1), 152–163, CC BY-NC. [Enlace][herrera2020] (`Herrera-Sosa_2020_Desempeno_termico_sillar_Arequipa_CC-BY-NC.pdf`).
- Gobierno de Australia. *Your Home: Australia's guide to environmentally sustainable homes*. Páginas [Sombras][yh-sombra] · [Orientación][yh-orient] · [Masa térmica][yh-masa] · [Vidrio][yh-vidrio] · [Enfriamiento pasivo][yh-cool]. Leídas en línea; no descargadas.
- US EPA WaterSense (2022). *Outdoor pool guide*. [Enlace][epa] (`EPA_WaterSense_2022_Outdoor_pool_guide.pdf`).
- NASA POWER, Climatology API v2.10.2, punto 16.6° S, 71.9° O. [Enlace][power] (`NASA POWER climatologia La Joya (lat -16.6, lon -71.9).json`).
- Global Solar Atlas (Banco Mundial / Solargis), punto 16.59° S, 71.92° O. [Enlace][gsa] (`GlobalSolarAtlas_La_Joya_-16.59_-71.92.json`).
- Open-Meteo, Historical Weather API (reanálisis ERA5), 2015–2024. [Enlace][openmeteo] (`OpenMeteo_ERA5_La_Joya_2015-2024_resumen.csv`).

[apl-indice]: https://www.patternlanguage.com/apl/aplsample/aplsamplesummary.htm
[apl159]: https://www.patternlanguage.com/apl/aplsample/apl159/apl159.htm
[apl-urb]: https://urbigenous.net/a-pattern-language/
[p105]: https://urbigenous.net/a-pattern-language/pattern-105.html
[p112]: https://urbigenous.net/a-pattern-language/pattern-112.html
[p127]: https://urbigenous.net/a-pattern-language/pattern-127.html
[p128]: https://urbigenous.net/a-pattern-language/pattern-128.html
[p129]: https://urbigenous.net/a-pattern-language/pattern-129.html
[p130]: https://urbigenous.net/a-pattern-language/pattern-130.html
[p131]: https://urbigenous.net/a-pattern-language/pattern-131.html
[p132]: https://urbigenous.net/a-pattern-language/pattern-132.html
[p133]: https://urbigenous.net/a-pattern-language/pattern-133.html
[p134]: https://urbigenous.net/a-pattern-language/pattern-134.html
[p135]: https://urbigenous.net/a-pattern-language/pattern-135.html
[p136]: https://urbigenous.net/a-pattern-language/pattern-136.html
[p137]: https://urbigenous.net/a-pattern-language/pattern-137.html
[p138]: https://urbigenous.net/a-pattern-language/pattern-138.html
[p139]: https://urbigenous.net/a-pattern-language/pattern-139.html
[p161]: https://urbigenous.net/a-pattern-language/pattern-161.html
[p167]: https://urbigenous.net/a-pattern-language/pattern-167.html
[p190]: https://urbigenous.net/a-pattern-language/pattern-190.html
[p197]: https://urbigenous.net/a-pattern-language/pattern-197.html
[p198]: https://urbigenous.net/a-pattern-language/pattern-198.html
[hillier2025]: https://research.chalmers.se/publication/548601/file/548601_Fulltext.pdf
[hanson1982]: https://www.epfl.ch/labs/lasur/wp-content/uploads/2018/05/HANSONand-HILLIER.pdf
[burley2022]: https://www.hvl.no/siteassets/hvl-internett/arrangement/2022/13sss/387burley.pdf
[santana2022]: https://www.hvl.no/siteassets/hvl-internett/arrangement/2022/13sss/415santana.pdf
[hussein2026]: https://vbn.aau.dk/ws/files/817596205/Manuscript-Compression-Expansion.pdf
[zhang2023]: https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1284556/full
[dosen2016]: https://cityterritoryarchitecture.springeropen.com/articles/10.1186/s40410-016-0033-1
[baborska2016]: https://eprints.whiterose.ac.uk/101313/3/Baborska_Stevenson_Chatterton_ICEpaper2015.pdf
[matsuda2017]: https://www.mdpi.com/2075-5309/7/1/14
[su2026]: https://centaur.reading.ac.uk/128411/1/natural-ventilation-reduces-cooking-related-pm2-5-peaks-indoors.pdf
[dautovich2019]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6814154/
[catedral]: https://en.wikipedia.org/wiki/Cathedral_effect
[appleton]: https://en.wikipedia.org/wiki/Jay_Appleton
[flc]: https://www.fondationlecorbusier.fr/wp-content/uploads/2022/05/2049_5528.pdf
[esherick]: https://en.wikipedia.org/wiki/Margaret_Esherick_House
[robie]: https://en.wikipedia.org/wiki/Robie_House
[equis]: https://arquitecturaviva.com/obras/casa-equis-canete
[pachacamac]: https://www.archdaily.com/20118/pachacamac-house-longhi-architects
[senamhi-normales]: https://www.senamhi.gob.pe/load/file/01401SENA-77.pdf
[senamhi-boletines]: https://www.senamhi.gob.pe/load/file/04005SENA-70.pdf
[em110]: https://cdn.www.gob.pe/uploads/document/file/2366726/72%20EM.110%20CONFORT%20T%C3%89RMICO%20Y%20LUM%C3%8DNICO%20CON%20EFICIENCIA%20ENERG%C3%89TICA.pdf
[wieser]: https://arquitectura.pucp.edu.pe/wp-content/uploads/2018/06/CUADERNOS-14_edicion-digital.pdf
[herrera2020]: https://revistadearquitectura.ucatolica.edu.co/article/view/2261
[yh-sombra]: https://www.yourhome.gov.au/passive-design/shading
[yh-orient]: https://www.yourhome.gov.au/passive-design/orientation
[yh-masa]: https://www.yourhome.gov.au/passive-design/thermal-mass
[yh-vidrio]: https://www.yourhome.gov.au/passive-design/glazing
[yh-cool]: https://www.yourhome.gov.au/passive-design/passive-cooling
[epa]: https://www.epa.gov/system/files/documents/2022-09/ws-outdoor-pool-guide.pdf
[power]: https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=T2M,T2M_MAX,T2M_MIN,RH2M,WS2M,WS10M,WD10M,ALLSKY_SFC_SW_DWN,PRECTOTCORR&community=SB&longitude=-71.9&latitude=-16.6&format=JSON
[gsa]: https://api.globalsolaratlas.info/data/lta?loc=-16.59,-71.92
[openmeteo]: https://archive-api.open-meteo.com/v1/archive?latitude=-16.59&longitude=-71.92&start_date=2015-01-01&end_date=2024-12-31&hourly=temperature_2m,relative_humidity_2m,wind_speed_10m,wind_direction_10m,shortwave_radiation,precipitation&timezone=America%2FLima&wind_speed_unit=ms
[minedu2023]: https://repositorio.minedu.gob.pe/handle/20.500.12799/9323
[aguilar]: https://riunet.upv.es/handle/10251/174852
