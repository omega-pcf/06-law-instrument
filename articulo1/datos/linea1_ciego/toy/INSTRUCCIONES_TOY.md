# Codificación ciega: modelos de juguete (2026-11-03)
Unidad: un registro de OpenAlex (título y resumen). Lista de id en el archivo indicado por el encargo.
Obtención: en el navegador (pestaña con origen https://api.openalex.org, herramienta javascript), por lotes de hasta 50 id:
`https://api.openalex.org/works?filter=openalex_id:W1|W2|...&per_page=50&select=id,title,abstract_inverted_index,primary_location`
Reconstruye el resumen desde el índice invertido.

Clases (asigna exactamente una):
- P — El trabajo trata el modelo de juguete como objeto: cómo se construye un modelo de juguete, qué representa o qué relación guarda con el sistema que modela, su estatus epistémico, su justificación, o qué se puede aprender de los modelos de juguete en general. No basta con construir uno.
- U — Construye, estudia o usa un modelo de juguete (o lo propone) sin discutirlo como tal.
- T — El término aparece de paso o el tema es otro.
- N — No académico: autopublicado o especulativo, sin aparato académico reconocible.
Sin resumen: codifica por título y marca `solo_titulo: true` (si el título no basta para P o U, usa T).
`motivo`: una frase específica del contenido.
No abras otros archivos de este directorio ni de directorios vecinos salvo la lista asignada.
Salida: lista JSON `{"id","titulo","clase","motivo","solo_titulo","codificador"}` en el archivo indicado.
