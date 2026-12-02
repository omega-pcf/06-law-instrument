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

### 3.4 Expansión y saturación
1. Ronda *n*: términos nuevos propuestos a partir de títulos y resúmenes de la muestra de la ronda anterior (coocurrencias), no de la intuición del investigador.
2. Para cada ronda: total del incremento `S AND (nuevos) AND NOT (unión anterior)` en revista y muestra de 20 del incremento.
3. Regla de parada: el incremento pertinente estimado < 5 % de la dimensión. Se itera hasta cumplirla o hasta un máximo de 4 rondas; si no se cumple, el estimado se reporta como cota inferior.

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
| 3.4 Expansión y saturación | **En curso**: ronda 1 con las semillas nuevas (95 consultas, con clave); las rondas siguientes salen de coocurrencias en títulos y resúmenes de la muestra |
| 3.5 Exclusiones | Hecho (relationism, conventionalism, fundamentality; 8 por precisión) |
| 3.6 Codificación | **Por rehacer**: hecha por título y sin registro por registro |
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
- 30 oct: verificación término por término; simetría, saturación ronda 3, series y estatus; línea 2 (Langlands, Weil).

---

## 8. Otros pendientes del artículo (fuera de la parte extensiva)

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
