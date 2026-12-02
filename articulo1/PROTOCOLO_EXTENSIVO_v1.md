# Protocolo de la parte extensiva — Artículo 1

**Estado:** v1, 30 de octubre de 2026. Documento de continuidad: qué se hace, en qué orden, con qué archivos, y qué debe contener la sección de Resultados. Se actualiza al final de cada sesión de trabajo. Ninguna cifra entra al artículo si no sale de los archivos aquí descritos.

---

## 1. Qué se mide

**Línea 1 (sesgo).** Si en la publicación sobre teoría de cuerdas y gravedad cuántica la relación entre la representación matemática y lo representado aparece como parte del problema, y en qué proporción frente a otras formas de tratar el problema.

**Línea 2 (conexiones).** Qué relaciones entre la gravedad cuántica y la matemática existen en la literatura, y desde qué lado se nombran.

---

## 2. Fuentes de datos y archivos

| Archivo | Contenido | Quién lo produce |
|---|---|---|
| `vocabulario.json` | Semillas por dimensión con su fuente exacta (pasaje de SEP o categoría de PhilPapers), términos de expansión por ronda, estado de cada término | Pasos 3.1–3.3 |
| `consultas_openalex.json` | Toda consulta: cadena, filtro, URL, fecha, total, grupos, registros de muestra | Script de consultas |
| `codificacion.json` | Por cada registro muestreado: id, título, año, dimensión, clase asignada, criterio, codificador | Paso 3.5 |
| `analisis.py` | Lee los tres archivos y genera todas las tablas y cifras del texto | — |
| `salidas/` | Tablas en LaTeX y CSV generadas por `analisis.py` | `analisis.py` |
| `reproducir_consultas.py` | Vuelve a ejecutar todas las consultas y compara totales | — |

Base: API de OpenAlex, campo `title_and_abstract.search` (lematiza). Filtro de revista: `primary_location.source.type:journal`. Muestras: `sample=20&seed=7`. Se usa clave de API propia para no depender del presupuesto compartido.

---

## 3. Procedimiento (en este orden)

### 3.1 Corpus base
- `S` = `("string theory" OR "quantum gravity")`.
- Se cuenta en todos los registros y en revista. Las dos cifras se reportan siempre.

### 3.2 Dimensiones
Seis dimensiones, derivadas del planteamiento: metodológica, ontológica, metafísica (kantiana), epistemológica, representacional, formativa e institucional. Más la selección de vacío (segunda tesis) y dos filas de control: realismo crítico, teoría de la representación. Realismo estructural se asigna a la epistemológica.

### 3.3 Semillas (externas)
Las semillas de **todas** las dimensiones salen de fuentes ajenas a esta investigación, por un procedimiento repetible:
1. **SEP**, entradas «Quantum Gravity», «Philosophy of Mathematics» (aplicabilidad), «Scientific Representation», «Structural Realism», «Kant's Philosophy of Science» (fechas de consulta registradas).
2. **PhilPapers**, nombres de categorías bajo Philosophy of Physics y Philosophy of Mathematics.
3. Regla de extracción: se toman los términos técnicos que aparecen en los encabezados y en el índice de cada entrada, y los nombres de categoría; cada término se asigna a una dimensión con una regla escrita (glosario de dimensiones en `vocabulario.json`).
4. Cada semilla queda en `vocabulario.json` con su fuente exacta (entrada, sección o categoría).

### 3.4 Expansión y saturación (regla aprobada el 30 oct 2026)
Derivada de la metodología declarada: codificación deductiva flexible y ciclo extensivo–intensivo (Fletcher), adecuación muestral (Krippendorff), corroboración con fuentes (Joyeux-Prunel).
1. **Deductiva:** semillas de la teoría (`vocabulario.json`).
2. **Inductiva, dos fuentes:** (a) sintagmas de 1–3 palabras en título y resumen de los registros codificados P de la muestra de la dimensión; (b) título, resumen y palabras clave en OpenAlex de las fuentes de la lectura intensiva asignadas a la dimensión (`fuentes_intensivas.json`). Candidato = sintagma presente en al menos 2 documentos distintos, no presente ya en la dimensión, y que no sea término técnico de física (teorías, objetos, métodos de cálculo) ni palabra genérica.
3. **Prueba de cada candidato:** incremento `S AND candidato AND NOT unión` en revista y muestra de 20 del incremento, codificada. Se conserva si aporta al menos un P. La ronda termina cuando el incremento pertinente estimado es < 5 % de la dimensión; máximo 4 rondas.
4. **Tamaño de muestra:** 20 por dimensión; si hay ≤ 2 P, se amplía a 50 (0/50 acota la proporción en ~6 % al 95 %).
5. **Ausencia con alcance:** si tras la expansión una dimensión sigue sin P, se reporta como ausencia con su cota; no se amplía la búsqueda para llenarla.


### 3.4 bis Integración del vocabulario del campo (corrección, 30 oct)
Error corregido: el vocabulario nuevo (SEP + PhilPapers) había sustituido al vocabulario del campo construido y verificado el 29–30 oct (las palabras que usa la literatura: falsifiability, testability, non-empirical, Kuhn, Lakatos, naturalness, landscape, swampland, vacua, curriculum, textbook, scientific community, physical mathematics, Wigner, physical reality, many worlds, measurement problem, etc.). Una investigación extensiva que no usa las palabras del campo es incompleta. Regla: el vocabulario de cada dimensión es la **unión** de (1) semillas externas, (2) vocabulario del campo de las rondas previas (`consultas_openalex.json`, `lote3`, `lote4`), (3) candidatos inductivos retenidos. Se mantienen las exclusiones con evidencia (relationism, conventionalism, typicality, emergence, fundamentality). `multiverse` se asigna solo a selección de vacío. Detalle por término y origen en `vocabulario.json` (campo `origenes`).

Uniones integradas en revista (`uniones_integradas.json`): vacío 1754; metodológica 1865; ontológica 497; metafísica 235; epistemológica 92; representacional 368; formativa 212.
Estimación por estratos: estrato A = unión de semillas externas (muestras n=50 o n=20 ya codificadas); estrato B = candidatos de la ronda 2 (codificados); estrato C = vocabulario del campo que no está en A ni B (incremento por dimensión, por codificar con muestra con semilla 7 o censo si ≤ 50). Las muestras con semilla requieren la API directa (TinyFish); el conector OpenAlex no admite `sample`/`seed`.

**Estrato C hecho (30 oct, 11:40).** Conteos y muestras n=50, semilla 7, con la API directa desde el navegador del escritorio (`rondaC_resultados.json`; copia por TinyFish en `rondaC_resultados_tinyfish.json`, coincide). 310 registros codificados (ronda `rC-campo-n50`; `codificacion.json` = 831). Estimación por estratos en `estimacion_estratos.py` → `estimacion_estratos.json` (B ponderado por candidato):

| Dimensión | Revista integrada | A | B | C | Pertinentes est. | % |
|---|---|---|---|---|---|---|
| Vacío | 1754 | 103 | 42 | 288 | 433 | 24,7 |
| Metodológica | 1865 | 21 | 169 | 14 | 204 | 10,9 |
| Ontológica (P) | 497 | 88 | 19 | 25 | 132 | 26,6 |
| Metafísica | 235 | 26 | 1 | 4 | 31 | 13,0 |
| Epistemológica | 92 | 33 | 0 | 3 | 36 | 38,9 |
| Representacional | 368 | 9 | 0 | 5 | 14 | 3,8 |
| Formativa | 212 | 5 | 8 | 14 | 27 | 12,8 |

**Ampliación y cierre (30 oct, 12:00).** *testability* ampliada a n=50 (4/50 P; combinada 6/70): metodológica ≈ 180 pertinentes (9,7 %). Ronda 3 (`ronda3_resultados.json`): candidatos de los P de r2 y del estrato C; retenidos *measure problem* (vacío, +1), *interpretation of quantum mechanics* (ontológica, +3), *theory of everything* (metodológica, +15 ≈ 8 %); *unity of science* y *research funding* = 0. Ronda 4 solo en metodológica: sin candidatos nuevos no técnicos ni genéricos. **Todas las dimensiones saturadas.** Vocabulario final en `vocabulario.json` (campo `cierre_expansion`).

**Uniones finales, series y lugares (30 oct, 12:10)** → `datos/final_series_lugares.json`. Revista / todos: vacío 1757/4021; metodológica 1940/7046; ontológica 517/3117; metafísica 235/862; epistemológica 92/500; representacional 368/1310; formativa 212/750; base 26 546/55 094. Por mil artículos del corpus (revista), 1986–95 → 2016–26: metodológica 15→105; vacío 24→84; ontológica 6→29; metafísica 2→13; epistemológica 1→6; representacional 12→15 (plana); formativa 4,5→10→7 (cae). Lugares: vacío y metodológica en revistas de física (JHEP, PRD); ontológica, metafísica y epistemológica en revistas de filosofía (SHPMP, Synthese, Found. Phys.); formativa en Physics Today y reseñas. Pendiente: PC1, línea 2, `analisis.py`, reescritura de 3.1.

**PC1 final (30 oct, 12:20)** → `datos/pc1_final.json`. R = dimensión representacional final; U = (unification OR unified OR "theory of everything"). S∧R 1310/368; S∧U 6508/1284; S∧U∧R 385/38 (todos/revista): 3,0 % de la unificación en revista usa términos de representación. Muestra n=20, semilla 7, de S∧U∧R en revista: 2 P (geometrización en física teórica; SU(2) en la física del siglo XX), 2 parciales, 11 técnicos, 5 no académicos → ≈ 4 pertinentes. **`analisis.py` hecho**: genera `datos/tablas/tab_dimensiones.tex`, `tab_periodos.tex`, `tab_pc1.tex` desde los archivos de datos.

### 3.5 Exclusión de términos
- **Por lematización:** se compara el total del término con el de su raíz; si la raíz explica el total (p. ej., *relationism* → *relation*), se excluye. Regla y evidencia en `vocabulario.json`.
- **Por precisión:** término con 0 pertinentes en una muestra de 20 de su propio aporte se excluye.

### 3.6 Codificación de las muestras
- Categorías por dimensión (definidas en Métodos): *pertinente* (trata el tema de la dimensión como problema), *conceptual interno* (solo ontológica), *técnico*, *no pertinente/autopublicado*.
- Se registra cada registro en `codificacion.json`. Criterio por título y resumen (no solo título).
- Segundo codificador independiente en al menos una submuestra; acuerdo con alfa de Krippendorff. Hasta tenerlo, las cifras se reportan como codificación de un solo codificador.

### 3.7 Simetría
Mismo procedimiento (semillas externas, expansión, saturación, muestra de revista, codificación) para todas las dimensiones, incluidas selección de vacío y metodológica.

### 3.8 Series y estatus
- Serie: `group_by=publication_year`, en revista, por mil del corpus base de cada periodo (2000–2009, 2010–2019, 2020–2026).
- Estatus: proporción en revista frente a todos los registros, por dimensión.

### 3.9 PC1 (representación y unificación)
`R` = términos de la dimensión representacional (definición final), `U` = `(unification OR unified OR "theory of everything")`. Conteos de `S∧R`, `S∧U`, `S∧U∧R` en todos y en revista; muestra de 20 en revista de `S∧U∧R`, codificada.

### 3.10 Lugares de publicación
Agrupación por revista (`group_by=primary_location.source.id`) de la dimensión representacional, de la unión de las dimensiones filosóficas y del cruce realismo crítico × física.

### 3.11 Línea 2
Mismo procedimiento con dimensiones de la línea 2 (teoría de números, geometría no conmutativa / F₁, categorías, matrices aleatorias, dualidad–Langlands), semillas desde MSC 2020 y la entrada de SEP correspondiente.

---

## 4. Qué debe contener la sección 3.1 del artículo

1. Párrafo de procedimiento (una frase que remite a Métodos y al apéndice).
2. **Tabla de dimensiones** con columnas: Todos · Revista · % en revista · Por mil (revista) · Pertinentes (n/20) · Estimado · Saturación. Encabezado con las dos bases (55 067 / 26 543).
3. Tres niveles (fundamentos; discusión epistemológica; matemática como representación), cada cifra con su referencia a la tabla.
4. **Tabla PC1** (`S∧R`, `S∧U`, `S∧U∧R`, todos y revista) y su muestra codificada.
5. Serie por periodos (tabla) y estatus de publicación.
6. Lugares de publicación, con el conjunto sobre el que se calculó cada agrupación.
7. Exclusiones y saturación (qué se excluyó y por qué; qué no saturó).
8. Relación con la primera ronda: qué midió, por qué la ronda final la reemplaza (simetría) y dónde queda registrada.

Toda cifra del texto sale de `salidas/` generadas por `analisis.py`.

**Apéndice A:** A.1 matriz de vocabulario (término, dimensión, fuente exacta, ronda, estado, total, aporte, precisión); A.2 consultas complementarias y de la primera ronda; A.3 resumen de codificación por dimensión.

---

## 5. Estado de ejecución (30 oct 2026)

| Paso | Estado |
|---|---|
| 3.1 Corpus base | Hecho |
| 3.2 Dimensiones | Hecho (falta asignar realismo estructural) |
| 3.3 Semillas externas | **Hecho (30 oct)**: `datos/vocabulario.json`, 77 términos de 11 entradas de la SEP y de PhilPapers, con fuente exacta por término; regla de extracción escrita en el archivo |
| 3.4 Expansión y saturación | **Ronda 2 completa (30 oct)**. Las 14 consultas faltantes se corrieron con el conector OpenAlex (misma consulta; verificado: string theory landscape = 60 en ambas vías); incrementos ≤ 50 se codificaron como censo. Saturación (`saturacion.py` → `saturacion_r2.json`, incremento pertinente estimado / pertinentes estimados): vacío 43,5 % sigue; metodológica 804 % sigue (testability: 1649 en revista, 2/20 P); ontológica 24,8 % sigue; metafísica 3,9 % **satura**; epistemológica y representacional sin candidatos retenidos, **saturan**; formativa 160 % sigue (string theorists 7/46 P). Siguiente: ronda 3 para vacío, metodológica, ontológica y formativa |
| 3.5 Exclusiones | Hecho, con evidencia: relationism = relation (1734), typicality = typical (225), conventionalism = conventional (519), fundamentality; 8 por precisión |
| 3.6 Codificación | **En curso**: `codificacion.json` con 140 registros de ronda 1 (n=20 por dimensión); codificando muestras n=50 de vacío, ontológica, metafísica y representacional |
| 3.7 Simetría | Hecho con las semillas actuales |
| 3.8 Series y estatus | Hecho con las definiciones actuales |
| 3.9 PC1 | Datos de la primera ronda; **por rehacer** con `R` = dimensión final |
| 3.10 Lugares | Datos de la primera ronda; **por rehacer** sobre los conjuntos finales |
| 3.11 Línea 2 | Pendiente |
| `analisis.py`, `codificacion.json`, `vocabulario.json` | **Por hacer** |
| `reproducir_consultas.py` | **Por corregir** al formato unificado |

## 6. Consultas estimadas para completar
Semillas y expansión (≈ 6 dimensiones × 2–4 rondas × 2) + PC1 y lugares (≈ 8) + línea 2 (≈ 40): unas 120–150 consultas. Requiere clave de OpenAlex.

## 7. Registro de sesiones
- 29 oct: primera ronda (bloques A, B, C, D); vocabulario por dimensiones, ronda 2.
- 30 oct (tarde): regla de expansión aprobada; rondas 1, 1b, 1c, 1d con vocabulario externo.
- 30 oct: verificación término por término; simetría, saturación ronda 3, series y estatus; línea 2 (Langlands, Weil).

---

## 8. Otros pendientes del artículo (fuera de la parte extensiva)

### 8.0 Estructura según los pasos del realismo crítico (nota de Jorge, 30 oct)

Fletcher (2020): «CR involves several key steps: identification of demi-regularities, abduction (also known as theoretical redescription), and retroduction.» El artículo debe seguir esos pasos con precisión:

| Paso de Fletcher | Dónde va en el artículo | Contenido |
|---|---|---|
| Demi-regularidades | Resultados | Los patrones que señalamos en los datos: proporciones por dimensión, ausencias (representacional), series, estatus, lugares de publicación |
| Abducción / redescripción teórica | Discusión, primera parte | Releer lo observado desde la teoría: la teoría del conocimiento kantiana (todo el desarrollo de Kant), la teoría de la representación, las metodologías estructuralistas |
| Retroducción | Discusión, segunda parte | Usada **de forma distinta** a la habitual (ver abajo) |

**La retroducción en este artículo.** No preguntamos qué mecanismos sociales hacen posible el vacío ni qué causa el sesgo. Preguntamos si el sesgo es justificable o no, y lo proponemos verificar o refutar explorando el territorio que el sesgo deja oculto: qué podemos hacer para deconstruir, desterritorializar o descolonizar el sesgo, y qué evidencia empírica indica el territorio a explorar. Ahí entra la línea 2: los puntos en común entre dominios matemáticos escondidos detrás del sesgo (Kapustin–Witten / Rosetta de Weil; toros no conmutativos / F₁). La exploración es empírica porque la física es en esencia una ciencia empírica, pero no es exploración empírica de la física misma, sino de las posibilidades del lenguaje matemático pertinentes para las descripciones físicas.

**Por hacer:**
- Reordenar la Discusión: (1) abducción (Kant, representación, estructuralismo); (2) retroducción en el sentido anterior, con la línea 2 y la sección de dualidad.
- Corregir la fila «Retroducción» de la Tabla `tab:operacion` (hoy dice «La academia empírica —formación y revistas— como mecanismo del sesgo»): debe describir la retroducción como exploración del territorio oculto tras el sesgo. Declarar en Métodos que la retroducción se usa de este modo y por qué.
- Revisar que la sección 1.5 y el resumen describan los pasos igual.
- Verificar contra el PDF de Fletcher las páginas citadas en la tabla (pp. 181, 184, 186) y la cita de los pasos.

**Cita de los tres niveles (Fletcher 2020, texto aportado por Jorge).** Fletcher: el nivel *empírico* es el de los eventos tal como los experimentamos, mediados por la experiencia e interpretación humanas; es el nivel transitivo, donde ocurren ideas, significados, decisiones y acciones sociales, que pueden ser causales. El *actual* es el de los eventos que ocurren los experimentemos o no, sin filtro de la experiencia, a menudo distintos de lo observado (Danermark et al., 2002, p. 20). El *real* es el de las estructuras y mecanismos causales, propiedades inherentes de objetos o estructuras que producen los eventos. Lo presenta como un «iceberg» de tres capas (Figura 1).

Revisión de lo que dice el artículo (§1.3, «Realismo crítico»):
- **Incorrecto:** el nivel *actual* aparece como «las prácticas de investigación y de formación». Según Fletcher, las prácticas, decisiones y acciones sociales están en el nivel *empírico*; el actual es el de los eventos que ocurren independientemente de que se los observe. Corrección propuesta: empírico = lo que registramos e interpretamos (artículos, libros de texto, planes de estudio, críticas, y nuestros conteos y lecturas de ellos), incluidas las prácticas y decisiones de la comunidad; actual = lo que efectivamente se publica, se enseña y se investiga, lo observemos o no (el universo de la literatura del que nuestras consultas son una muestra mediada por OpenAlex y el vocabulario); real = los mecanismos, incluidas las estructuras matemáticas y las instituciones.
- **Impreciso:** «los tres niveles de Fletcher». Son de la ontología del realismo crítico (Bhaskar; Danermark et al. 2002), presentados por Fletcher. Escribir «los tres niveles de la ontología del realismo crítico (Fletcher 2020, siguiendo a Danermark et al. 2002)» y agregar la ficha de Danermark.
- **Correcto:** en la Discusión (dualidad), «lo descrito corresponde al nivel empírico» y «el nivel real, el de los mecanismos». Fletcher llama al empírico «nivel transitivo»; revisar que la frase sobre «dimensión transitiva» no lo contradiga.
- **Correcto:** «lo social también es real», que es compatible con que las acciones sociales sean causales.


**Línea 2: referentes de la abducción y procedimiento (nota, 30 oct).** Jorge: la línea 2 sigue el mismo procedimiento extensivo, pero su análisis no busca causas sistémicas (eso es un programa aparte, desde las ciencias sociales) sino si hay elementos significativos escondidos detrás del vacío. Referentes que el artículo ya declara para ese análisis: (1) metodologías estructuralistas (§1.3: Saussure; Foucault —episteme, formaciones discursivas, genealogía—; Al-Amoudi para su compatibilidad con el realismo crítico), en la forma de un estructuralismo con referente e histórico cuyo criterio es la **invariancia estructural**: reconocer el mismo mecanismo bajo nombres y disciplinas distintos; (2) teoría de la representación (Chartier, Marin; van Fraassen; French y Saatsi): dimensión transitiva y reflexiva, grado de precisión; (3) crítica kantiana: límites y condiciones de posibilidad, que en la línea 2 son las separaciones demostradas (Frobenius–Hurwitz, Gödel, Tarski, Lawvere); (4) modelo de correspondencia entre géneros: la piedra Rosetta de Weil y Kapustin–Witten; (5) explicación contrastiva (tabla `tab:operacion`). Por hacer: nombrar estos referentes explícitamente en el procedimiento de la línea 2 (Métodos), corregir la fila «Retroducción» de `tab:operacion`, y codificar la línea 2 con clases propias derivadas de PC4–PC5 (técnica / estructura; nombrada desde un lado / desde los dos).

**Crítica kantiana y los tres niveles (nota de Jorge, 30 oct).** La crítica kantiana se articula con los tres niveles del realismo crítico (empírico/transitivo, actual, real/intransitivo; ver 8.0). En la línea 2: empírico = las relaciones tal como están escritas y nombradas (lo que contamos y leemos); actual = las relaciones entre estructuras matemáticas que existen las nombre o no la literatura (p. ej., el mismo toro no conmutativo en la teoría M y en Manin antes de que alguien los identifique); real = las estructuras invariantes que producen esas correspondencias. La crítica determina los límites del paso de lo transitivo a lo intransitivo: las separaciones demostradas (Frobenius–Hurwitz, Gödel, Tarski, Lawvere) son esos límites, demostrados dentro de la propia matemática. Corrección del matiz (Jorge, 30 oct): NO presentar a Bhaskar «contra el idealismo trascendental», porque eso insinúa negar la metafísica e introduce una incoherencia con el artículo. Lo que el artículo ya establece (§1.3): (a) el realismo crítico del paradigma es de raíz neokantiana (Hessen, Messer, Besteiro; Riehl), distinto del de Bhaskar, del que se toman solo la distinción transitivo/intransitivo y la falacia epistémica; (b) metafísica = investigación de las condiciones de posibilidad del conocimiento, que incluye los principios lógicos y formales del pensar: pensar sobre lo que no se verifica a posteriori es pensar sobre el pensar mismo y sus reglas, y de ahí las reglas de la epistemología; (c) «el empirismo como ocultamiento»: rechazar la metafísica no la evita, la ejerce sin examen. Por tanto, el argumento trascendental de Bhaskar es él mismo una investigación metafísica en este sentido, y las separaciones demostradas son conocimiento *a priori* de los límites del conocimiento obtenido desde las reglas del pensar (demostración), es decir, metafísica en el sentido del artículo y no su negación. La articulación correcta: la crítica (§1.3) fija los límites del paso de lo transitivo a lo intransitivo, y esos límites se conocen por demostración. **Bisagra (Jorge, 30 oct):** la teoría del conocimiento tiene una dimensión *pura* —lógica, epistemológica pura: las reglas del pensar y los límites que se demuestran desde ellas (Kant; las separaciones demostradas)— y una dimensión *aplicada* —la epistemología de la práctica científica, en la que se enfoca Bhaskar (transitivo/intransitivo, falacia epistémica, niveles)—. El artículo es una bisagra entre las dos: lleva los límites demostrados de la dimensión pura al análisis del conocimiento efectivo de la física. Por hacer: decirlo en el párrafo inicial del Paradigma (§1.3) y en «Antecedentes de la postura», donde ya se distinguen el realismo crítico neokantiano y el de Bhaskar.

### 8.1 Integración de textos
- **Discusión, «El problema de conocimiento que subyace a la unificación»** (documento editable en claude.ai): integrarla al .tex después de «El sesgo y la justificación de nuestra tesis». Falta el **cierre de la Síntesis**, que se escribe cuando estén los datos finales de la línea 1.
- **«Investigación futura»:** el párrafo de trabajos en preparación (S₃ frente a GUE) se deja como está.
- **1.1:** el tercer párrafo («Esta distribución no es neutral…») repite el cierre del primero; decidir si se conserva. El segundo párrafo se reescribe con las cifras finales.
- **«Consecuencia de nuestra tesis» (1.2):** alinear su formulación con la tesis nueva («obstaculizada por un sesgo»).
- **Límites (Discusión):** actualizar al procedimiento final (codificación por resumen, segundo codificador, rondas sin saturar, lematización).
- **Marcadores que ya no aplican:** quitar «verificación término por término…» y «confirmar en el registro… línea 2» cuando se cierren.

### 8.2 Fichas bibliográficas por completar o verificar
- Artículo neocopenhaguiano (*Journal of Critical Realism*, 2015): autor, volumen, páginas.
- *Society, Subjectivity and the Cosmos* (JCR, 2011): autor, volumen, páginas.
- *Structural realism and quantum gravity* (2006): autor y fuente.
- *Structural pluralism and S-dualities* (2015): autor y fuente.
- Riehl, *From Neo-Kantianism to Critical Realism* (*Perspectives on Science*, 2007): autor, volumen, páginas.
- Grisales Herrera: fijar fuente (tesis Universidad del Tolima 2023 o Zenodo 2025, doi:10.5281/zenodo.17100303, como en `references.bib`).
- Joyeux-Prunel (2024): referencia completa.
- Huggett y Wüthrich, *Out of Nowhere*: año.
- Lawvere (1996), *Applied Categorical Structures*: páginas.
- Elvang, Herderschee y Morales (2026): actualizar a *JHEP* 07 (2026) 105 (está en `references.bib`).
- De Clerck, Hartnoll y Yang (2025): actualizar a *JHEP* 11 (2025) 160.
- Hartnoll y Yang (2025), Sonnino y Nardone (2024): ya verificadas.
- Weinberg (1987) y KKLT (2003): verificar en fuente.
- Ellis y Silk (2014): confirmar autoría en la página del artículo.
- Johansson y Matsubara: confirmar año. Cartwright y Frigg (2007): confirmar revista.
- Rickles (2013): verificar.
- Al-Amoudi, Marin, Drucker, McCarty, Chartier: completar fichas escritas de memoria.
- Penrose (2016): confirmar con cita a pasaje la caracterización usada en la primera tesis.
- Van Fraassen (2006): citar como fuente propia, no como tomado de Jaramillo Uribe.
- French y Ladyman (2003), *Synthese* 136: verificar y agregar a «Referentes en física».
- Fuentes de «Un trasfondo que no es exclusivo de la física» (Fleck, Hacking, Traweek, Pickering, Latour y Woolgar, Canguilhem, McCloskey, Lakatos, Scrinis): verificar.
- Wigner (1960), Witten (1995), Kapustin y Witten (2007), Maldacena (1998), Weil (1940 carta; 1948), Deligne (1974), Manin (1995), Connes y Consani (2010): verificadas; las de la Discusión se agregan al .tex al integrar.

### 8.3 Lectura intensiva (a pasaje)
- Fuentes centrales de las tres tesis: Hedrich (2007), Ellis y Silk (2014), Rovelli (2019), Susskind (2003), Dawid (2013).
- Fuentes de la línea 2: Connes, Douglas y Schwarz (1998), Manin (2004), Kapustin y Witten (2007).
- Fuentes nuevas de la segunda ronda: *Quantum gravity as a metaphysical problem* (2017); *Is a theory of everything possible?* (2021); *On the empirical coherence and the spatiotemporal gap problem* (2020); *Quantum gravity observables: observation, algebras, and mathematical structure* (2025); *Is Knowledge of Physical Reality Still Kantian?… Loop Quantum Gravity* (2018).
- Para el desglose por marco de la PC1: las 19 obras de *Studies in HPS B* y las 8 del *Journal of Critical Realism*.
- Referentes del paradigma: artículo neocopenhaguiano y Riehl (2007).

### 8.4 Validación
- Segundo codificador independiente; alfa de Krippendorff por dimensión.
- Réplica de los conteos en arXiv y Semantic Scholar (si son accesibles).
- Prueba del script de reproducción contra el registro completo.

### 8.5 Infraestructura
- Clave de API de OpenAlex (pendiente de Jorge).
- Consolidar `consultas_openalex_2026-10-29.json` en `consultas_openalex.json` (formato único) y retirar el archivo antiguo.

## 9. Notas de ejecución
- **Instantánea única.** El índice de OpenAlex cambia (el corpus base en revista pasó de 26 543 el 29 oct a 26 546 el 30 oct). Todas las cifras finales del artículo salen de las rondas ejecutadas con el vocabulario de `vocabulario.json`, en una misma fecha; las rondas anteriores (29–30 oct, vocabulario previo) quedan en `consultas_openalex.json` como trabajo exploratorio y se citan como tal.
- **Clave de API.** Se usa la clave de Jorge al consultar; no se guarda en ningún archivo ni en las URL registradas.
- **Muestras con resumen.** Desde la ronda 1 nueva, las muestras guardan el resumen (`abstract_inverted_index`) para codificar por título y resumen y para extraer coocurrencias.


## 10. Línea 2 — ronda 1 (30 oct, 13:00)
Archivos en `datos/linea2/`: `libro_de_codigos_l2.md` (aprobado), `vocabulario_l2.json` (semillas MSC2020 verificadas en la base de la AMS, más el vocabulario del campo), `l2_ronda1_resultados.json`, `codificacion_l2.json` (349 registros), `l2_resumen_r1.json` y `l2_separaciones_precisas.json`.
- **Corpus base** (cuerdas, gravedad cuántica, holografía, AdS/CFT, teoría M): 58 996 en revista y 107 621 en total. La holografía óptica aporta unos 25 000 de revista; se depura en la codificación.
- **Relaciones R estimadas en revista:** geometría no conmutativa ≈ 145; formas automorfas y Langlands ≈ 113; matrices aleatorias ≈ 93; zeta y funciones L ≈ 82; categorías y topos ≈ 26; primos ≈ 20; separaciones ≈ 7; razón áurea ≈ 2.
- **PC4 (técnica frente a estructura):** zeta y funciones L, 20 técnica y 16 estructura; geometría no conmutativa, 10 y 27; formas automorfas, 0 y 41.
- **PC5 (desde qué lado se nombra):** la física domina en todas las relaciones. Desde los dos lados: formas automorfas 16 de 41; zeta 6 de 36; primos 5 de 15; geometría no conmutativa 0 de 37.
- **PC6 (ausencias):** F₁ 0 en revista; multiplicación real 0.
- **PC7–PC8:** el término amplio de separaciones es casi todo ruido (1 R de 50). Los términos precisos dan 12 trabajos en revista sobre los teoremas de incompletitud, 1 sobre Frobenius y Hurwitz, 6 sobre Tarski, 0 sobre Lawvere y 15 sobre indecidibilidad.

Pendiente: ronda 2 (expansión inductiva y saturación) y relectura para el segundo codificador.

### Línea 2 — ronda 2 (30 oct, 13:20) → `datos/linea2/l2_ronda2_resultados.json`
Candidatos inductivos sacados de los registros R de la ronda 1, probados por incremento con muestras de 20 y semilla 7 (censo si son menos de 20). Todos se retienen porque aportan R:
- *Eisenstein series*: 16 de 20 son R, ≈28 en revista.
- *theta functions*: 14 de 20, ≈25.
- *elliptic genus*: 14 de 20, ≈36.
- *spectral triples*: 10 de 10 (censo), ≈10.
- *higher structures*: 6 de 9 (censo), ≈6.
- *orthogonal polynomials*: 10 de 20, ≈12.
- *matrix models*: 17 de 20, ≈741 en revista.

Saturación:
- **Saturan:** zeta y funciones L, primos, razón áurea y separaciones (sin candidatos retenidos).
- **No saturan:**
  - formas automorfas: +79 %;
  - geometría no conmutativa: +6,9 %;
  - categorías y topos: +23 %;
  - matrices aleatorias: +810 %, por *matrix models*. La gravedad 2D y el modelo de matrices IIB se nombran como «matrix models», no como «random matrix».

Siguiente: ronda 3 en las cuatro relaciones que no saturan.
- **GUE (30 oct, 13:30)** → `datos/linea2/l2_GUE.json`. GUE ya era semilla de matrices aleatorias. GUE en el corpus: 7 en revista, 40 en total. GUE cruzado con zeta o con los ceros de Riemann: 2 en revista, 28 en total, casi todo en Zenodo, Figshare y otros repositorios. La relación entre los ceros de ζ y la estadística GUE (Montgomery–Odlyzko), cruzada con cuerdas o gravedad cuántica, es una ausencia en revista (PC6).

### Línea 2 — rondas 3 y 4, cierre (30 oct, 13:45) → `datos/linea2/l2_ronda3_4_resultados.json`
- **Ronda 3.** El único candidato nuevo fue *modular invariance* (formas automorfas): 11 de 20 son R, ≈53 en revista, y se retiene. En geometría no conmutativa, categorías y matrices aleatorias no hubo candidatos nuevos, así que saturan.
- **Ronda 4.** Solo en formas automorfas, y no dio candidatos nuevos: satura en el máximo de la regla.
- **R estimadas en revista, finales:** matrices aleatorias ≈846, sobre todo por *matrix models*; formas automorfas y Langlands ≈255; geometría no conmutativa ≈155; zeta y funciones L ≈82; categorías y topos ≈32; primos ≈20; separaciones (término amplio) ≈7; razón áurea ≈2.
- **Ausencias en revista:** F₁ 0; multiplicación real 0; GUE con zeta 2; Lawvere 0.
- **PC4–PC5 finales (30 oct, 14:00)** → `datos/linea2/l2_pc4_pc5_final.json`. Releí por contenido los 101 registros R de las rondas 2 y 3 para asignar «lados». Porcentaje de R nombradas desde los dos lados, sobre registros únicos: primos 33 %; formas automorfas 28 % (27 de 96); zeta 17 %; matrices aleatorias 11 %; categorías 9 %; geometría no conmutativa 8 % (4 de 51); razón áurea y separaciones 0. Uso como técnica: zeta 20 de 36; geometría no conmutativa 10 de 51; matrices aleatorias 5 de 55; el resto, estructura.

### 10.x Relación nueva: amplitudes y períodos (2026-10-30)
Motivo: pregunta de Jorge por conexiones conocidas física–teoría de números no cubiertas por géneros (integrales de camino, amplitud de Veneziano, etc.). Semillas MSC2020 verificadas (81Q30, 11M32, 11G55, 14F42, 11S80, 11F22, 11F72, 16T05) + vocabulario del campo (Veneziano, Rademacher, Bost–Connes, cosmic Galois). Base S igual que las demás relaciones.
Unión: 278 revista / 701 todos. Muestra n=50 (seed 7, revista): R 27, T 17, N 6 → R est. ≈150 en revista.
R por lados: física 15, dos 7, matemática 5 (dos = 26 %). Uso: estructura 26, técnica 1.
Subcomponentes: p-ádico/Bruhat–Tits (AdS/CFT p-ádica, cuerdas p-ádicas) y moonshine/Rademacher dominan; Veneziano aparece sobre todo como T (historia de cuerdas sin teoría de números); MZV/polilogaritmos/motivos en revista son escasos (10, 8, 32); Bost–Connes y cosmic Galois: 0 en revista.
Pendiente: ronda 2 de expansión y regla de saturación para esta relación.

#### 10.x.1 Rondas 2–4 de amplitudes y períodos (2026-10-30)
Incrementos netos (excluyendo zeta_L y automorfas_langlands). R neto r1 ≈120. Ronda 2 (Borcherds, mock modular, Bruhat–Tits, Kloosterman): +26 (22 %). Ronda 3 (Siegel, Jacobi, género elíptico, número de clase): +23 (16 %). Ronda 4 (Eisenstein, theta, q-series, paramodular, Rankin–Selberg): +38 (22 %). No satura en el máximo de 4 rondas: se declara. R neto total ≈207. La expansión converge hacia objetos automorfos no cubiertos por los cuatro términos de automorfas_langlands: subcobertura de esa relación, a corregir.
ζ(−1) = −1/12: cubierto en zeta_L vía "zeta regularization" (20 revista); "-1/12", "Ramanujan summation" y "zeta(-1)" no son recuperables por texto (0/12 R, ruido). Datos: datos/linea2/l2_amplitudes_periodos_r2_4.json.

#### 10.y Ampliación de automorfas_langlands (2026-10-30)
Se agregan 11 términos de objetos automorfos (Eisenstein, theta, Jacobi, Siegel, Borcherds, mock modulares, género elíptico, paramodular, Rankin–Selberg, formas en singular). Incremento neto 175 revista; muestra 50: R 26 (física 15, dos 8, matemática 3) → +91. Ronda de saturación (Hecke, coeficientes de Fourier, invariancia modular, U-dualidad aritmética): +12 ≈3,5 % < 5 %: satura. R est. revista: 255 → ≈346; PC5 «dos» ≈29 %.
Estos objetos se reasignan desde amplitudes_periodos, que queda en ≈128 R netos; su saturación debe reexaminarse sin ellos. Datos: datos/linea2/l2_automorfas_ampliacion.json.
Reexamen de amplitudes_periodos sin los objetos automorfos: ronda 2 aporta Bruhat–Tits 2 + Kloosterman 1 = +3 sobre ≈120 (2,5 % < 5 %): satura en la ronda 2. R neto ≈123–128 (incluye class number y q-series de rondas posteriores). Se corrige así el «no satura» de 10.x.1, que se debía a objetos de otra relación.

#### 10.z Censo MSC2020 de la línea 2, ronda 1 (2026-10-30)
Partición externa aprobada por Jorge tras la auditoría (PLAN_CAMBIOS §14). Resultados en datos/linea2/l2_censo_msc.json y resumen en PLAN_CAMBIOS §14.4. Codificación por título, codificador 1; muestras de 20 (7–8 donde el universo es menor).

#### 10.w Reconstrucción reproducible de la línea 2 (2026-10-30, en curso)
- Definición: datos/linea2/registro/definicion_consultas_l2.json (base S ∪ BH por estratos; semillas MSC por regla literal verificada en la AMS; relaciones con semillas y expansiones retenidas; anulada la «ampliación» de automorfas fuera de regla).
- Conteos estrato S: registro/_res_S_raw.json (columnas 1–2 válidas: [revista, todos] en S; columnas 3–4 descartadas por precedencia ambigua de NOT; el estrato BH se recalcula como (BH ∧ q) − (BH ∧ S ∧ q)).
- Pendiente de diagnóstico: secciones 03, 40, 62, 68, 12, 08 con conteos inflados (términos genéricos); 46 nula por el carácter * en "C*-algebras"; 41 sin resultados.
- Interrumpido: la conexión con el navegador del escritorio se cayó durante el cálculo del estrato BH; el conector de OpenAlex agotó su cuota diaria (se renueva a medianoche UTC).
- Registro reproducible del estrato S: registro/consultas_openalex_l2_2026-10-30.json (112 consultas con URL; formato de reproducir_consultas.py).
- Lote pendiente preparado: registro/pendientes_lote.json (140 consultas: estrato BH como (BH∧q) − (BH∧S∧q), diagnóstico término por término de 03, 40, 62, 68, 12, 08, y 46 sin el término con *).
- Agregado: registro/construir_registro_l2.py genera consultas_openalex_l2_<fecha>.json (formato de reproducir_consultas.py, con URL sin clave) desde la definición y los conteos; registro parcial con 110 consultas del estrato S. Definición corregida: sin "C*-algebras" en 46.
- La cuota diaria del conector OpenAlex está agotada hasta medianoche UTC; la única vía es el navegador del escritorio.
- 2026-10-30 ~14:00: registro reproducible generado (datos/linea2/registro/generar_registro_l2.py → consultas_openalex_l2_2026-10-30.json, 336 consultas con URL exacta, sin clave; compatible con reproducir_consultas.py). Sección 46 corregida (sin "C*-algebras"). Estrato BH pendiente: el presupuesto diario de la API (clave personal y conector) se agotó; se reanuda tras el reinicio a medianoche UTC.
- 2026-10-30 ~20:15: estrato BH contado (registro/_res_BH_raw.json; se verificó que la forma con NOT y la resta dan lo mismo). Criterio 4 aplicado a términos de sección: excluidos computability, summability, regression, "topological fields", "artificial intelligence" (0/20; id de muestra reproducibles con semilla 7). Secciones 40 y 41 quedan en 0. Registro regenerado: 336 consultas con total. Muestreo y codificación: 97 muestras (1 586 registros; relaciones en estrato BH y secciones MSC en S y BH), repartidas en 4 lotes a codificadores agentes que no conocen la hipótesis, con INSTRUCCIONES_CODIFICACION.md y el libro de códigos; salida codif_lote_N.json.
- 2026-10-30 ~21:30: fiabilidad medida (ver PLAN_CAMBIOS §17.6; registro/fiabilidad_resultados.json y fiabilidad_claude_vs_ciego.json). Pertinencia ciega α=0,75; lados α=0,58 (no fiable); codificación previa de Claude α=0,61 (retirada). Lote 5 en curso: estrato S de las relaciones con la definición completa, muestras de 20.
- 2026-10-30 ~23:45: línea 1 recodificada a ciegas (α ciego-ciego 0,90), PC1 y 25 más citados a ciegas, criterio 4 término por término en ontológica y metafísica (3 exclusiones en metafísica), analisis.py sin ajustes fijos, tablas regeneradas en datos/linea1_ciego/tablas. Ver PLAN_CAMBIOS §19–19.1.
