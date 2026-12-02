# Instrucciones: precisión por término (criterio 4), dimensiones ontológica y metafísica (2026-10-30)
Archivo `lista_precision_terminos.json`: para cada término, `cadena`, `n_muestra`, `dimension`.
Muestra: `https://api.openalex.org/works?filter=title_and_abstract.search:<encodeURIComponent(cadena)>,primary_location.source.type:journal&sample=<n_muestra>&seed=7&per_page=<n_muestra>&select=id,title,abstract_inverted_index,primary_location&api_key=<CLAVE>` (la clave solo en la URL; nunca en archivos ni reportes).
Codifica cada registro con `libro_de_codigos.md` respecto de su `dimension` (P, C solo en ontológica, T, N). Sin resumen: por título, `solo_titulo: true`.
No abras codificaciones previas.
Salida: lista `{"indice","termino","dimension","id","titulo","clase","motivo","solo_titulo","codificador"}`.
