# Instrucciones: codificación ciega de la línea 1 (2026-10-30)
Libro de códigos: `libro_de_codigos.md` (aplícalo tal cual; clases P, C, T, N; «objeto de cada dimensión» para P). Cada registro trae `dimension` (seleccion_vacio, metodologica, ontologica, metafisica, epistemologica, representacional, formativa) e `id` de OpenAlex.
Obtención: en el navegador (pestaña en https://api.openalex.org), por lotes de hasta 50 id:
`https://api.openalex.org/works?filter=openalex_id:W1|W2|...&per_page=50&select=id,title,abstract_inverted_index,primary_location&api_key=<CLAVE>`
Reconstruye el resumen. La clave solo va en la URL; no la escribas en archivos ni reportes.
Reglas: sin resumen, codifica por título y marca `solo_titulo: true`. `motivo`: una frase específica del contenido. No consultes ninguna codificación previa (no abras ../codificacion*.json ni otros archivos de salida de codificadores).
Salida: lista `{"indice","dimension","id","titulo","fuente","clase","motivo","solo_titulo","codificador"}`; guarda tras cada lote.
