# Codificación ciega: modelos de juguete y afines (2026-11-03)
Unidad: un registro de OpenAlex (título y resumen). Obtén cada registro con la herramienta mcp__OpenAlex__get_work (cárgala con ToolSearch "select:mcp__OpenAlex__get_work" si hace falta), por su id W…; usa el resumen completo. Sin resumen: codifica por título y marca `solo_titulo: true`.

«Modelo de juguete y afines» = modelo de juguete (toy model), modelo de sondeo o de estudio (probing/study model), modelo mínimo (minimal model) o modelo idealizado / idealización, entendidos como un tipo de modelo deliberadamente simplificado.

Clases (una por registro):
- P — Trata ese tipo de modelo como objeto de reflexión: cómo se construye, qué representa o qué relación guarda con lo que modela, su estatus epistémico, su justificación, o qué se aprende con modelos así en general.
- U — Construye, estudia o usa un modelo de ese tipo sin discutirlo como tal.
- T — El término aparece en otro sentido (p. ej., «minimal models» de la teoría conforme, «idealization» de la topología difusa, «probing» como verbo) o el tema es otro.
- N — No académico: sin aparato académico reconocible.
`motivo`: una frase específica. No abras otros archivos de este directorio ni de directorios vecinos salvo tu lista.
Salida: lista JSON `{"id","titulo","clase","motivo","solo_titulo","codificador"}` en el archivo indicado.
