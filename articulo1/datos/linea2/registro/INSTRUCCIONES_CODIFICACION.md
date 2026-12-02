# Instrucciones de muestreo y codificación (línea 2, 2026-10-30)

Archivos (en este directorio):
- `lista_muestras.json`: lista de muestras; cada elemento tiene `item` (p. ej. `sec:14` = sección 14 de MSC2020; `rel:zeta_L` = relación), `estrato`, `cadena` (consulta exacta), `total_revista`, `n_muestra`.
- `lote_N_indices.json`: índices (posición en la lista) que te tocan.
- `libro_de_codigos_l2.md`: libro de códigos. Aplícalo tal cual.

## 1. Muestreo (reproducible)
Para cada índice, en el navegador (pestaña en https://api.openalex.org), ejecuta con fetch:
`https://api.openalex.org/works?filter=title_and_abstract.search:<encodeURIComponent(cadena)>,primary_location.source.type:journal&sample=<n_muestra>&seed=7&per_page=<n_muestra>&select=id,title,abstract_inverted_index,primary_location&api_key=<CLAVE>`
- Reconstruye el resumen desde `abstract_inverted_index`.
- No cambies la cadena, la semilla ni el tamaño.
- Si hay error 429 por presupuesto, detente y reporta en qué índice quedaste.
- La clave se usa solo en la URL del fetch. No la escribas en ningún archivo, salida ni reporte.

## 2. Codificación
Unidad: título + resumen (+ fuente). «Género matemático» de cada muestra:
- `sec:XX`: la sección XX de MSC2020 (nombre oficial; p. ej. 14 = geometría algebraica, 17 = anillos y álgebras no asociativas, incl. álgebras de Lie).
- `rel:zeta_L` funciones zeta y L; `rel:primos` números primos y teoría de números; `rel:automorfas_langlands` formas automorfas, modulares y Langlands; `rel:gnc_F1` geometría no conmutativa y cuerpo con un elemento; `rel:categorias_topos` categorías y topos; `rel:matrices_aleatorias` matrices aleatorias y modelos de matrices; `rel:razon_aurea` razón áurea; `rel:separaciones` separaciones demostradas entre géneros (álgebras de división, incompletitud, indecidibilidad, autorreferencia); `rel:amplitudes_periodos` amplitudes, períodos, valores zeta múltiples, polilogaritmos, motivos, p-ádicos, moonshine.
Para el estrato `BH`, el objeto físico de R es un agujero negro.
Codifica cada registro según el libro de códigos: `clase` (R/T/N); si R, `uso`, `lados`, `separacion`, `circularidad`; siempre `motivo`: una frase específica del contenido (no genérica). `solo_titulo` = true si no hay resumen.
Criterio de `lados`, por contenido del resumen: «dos» solo si el trabajo identifica o establece explícitamente el mismo objeto o estructura en la física y en la matemática (p. ej., demuestra un resultado matemático y lo identifica con un objeto físico); «física» si es un trabajo de física que usa el objeto matemático; «matemática» si es de matemática y usa la física como motivación.

## 3. Salida
Escribe `codif_lote_N.json`: lista de objetos
`{"indice", "item", "estrato", "id", "titulo", "fuente", "clase", "uso", "lados", "separacion", "circularidad", "motivo", "solo_titulo", "codificador": "agente-N"}`
(`uso`/`lados`/`separacion`/`circularidad` vacíos si no es R). Guarda el archivo cada vez que termines una muestra para no perder trabajo.
