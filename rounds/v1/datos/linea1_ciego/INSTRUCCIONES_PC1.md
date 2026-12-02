# Instrucciones: PC1 de la línea 1 (codificación ciega, 2026-10-30)
Pregunta PC1: ¿qué proporción de los trabajos sobre la unificación (S ∧ U) trata la relación entre la matemática y la física como problema de representación?
Archivo `lista_pc1.json`: `cadena_SUR` (consulta exacta) y dos muestras de revista:
- `pc1_n20`: `...&filter=title_and_abstract.search:<cadena>,primary_location.source.type:journal&sample=20&seed=7&per_page=20`
- `top25_citados`: misma cadena y filtro, `&sort=cited_by_count:desc&per_page=25`
Agrega `&select=id,title,abstract_inverted_index,primary_location,cited_by_count&api_key=<CLAVE>`. La clave solo va en la URL; no la escribas en archivos ni reportes.
Categorías (Métodos, §codificación, para S ∧ R):
- P: trata la relación entre matemática y física como problema (representación, aplicabilidad, papel o estatus de la matemática).
- parcial: trata los fundamentos de forma parcial (lo toca sin hacerlo su tema); se registra como T con `parcial: true`.
- T: técnico, con el término de paso.
- N: marco especulativo autopublicado o sin aparato académico.
Salida `pc1_ciego.json`: `{"muestra","id","titulo","fuente","citas","clase","parcial","motivo","solo_titulo","codificador"}`. No abras codificaciones previas (pc1_final.json, ../codificacion*.json).
