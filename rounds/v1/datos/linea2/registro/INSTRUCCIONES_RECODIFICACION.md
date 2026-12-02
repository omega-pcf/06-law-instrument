# Instrucciones: recodificación ciega y fiabilidad (línea 2, 2026-10-30)

Libro de códigos: `libro_de_codigos_l2.md`. Criterios adicionales: los de `INSTRUCCIONES_CODIFICACION.md`, sección 2 («género matemático» de cada `item`, criterio de `lados`), más estas reglas comunes:
- Registro sin resumen: R solo si el título muestra a la vez el objeto físico y el objeto del género; si no, T.
- «Matrix theory» o «Matrix string theory» en el sentido BFSS/BMN es un nombre de teoría física: T para el género «matrices» salvo que el trabajo use matrices aleatorias o modelos de matrices como objeto.
- N: no académico (autopublicado, especulativo sin aparato reconocible). Un trabajo académico de otro campo (holografía óptica, redes, medicina) es T.
- Estrato S: el objeto físico de R es de la gravedad cuántica, la teoría de cuerdas, AdS/CFT o los agujeros negros.

Obtención de los registros: no hay muestreo; los id ya están dados. En el navegador (pestaña en https://api.openalex.org), pide los registros por lotes de hasta 50 id:
`https://api.openalex.org/works?filter=openalex_id:W1|W2|...&per_page=50&select=id,title,abstract_inverted_index,primary_location&api_key=<CLAVE>`
Reconstruye el resumen. La clave solo va en la URL del fetch; no la escribas en archivos ni en reportes.

No consultes ninguna codificación previa (no abras codificacion_l2.json, codif_lote_*.json, codificacion_l2_muestras_*.json ni estimaciones_*.json): la codificación debe ser independiente.

Salida: lista de objetos `{"indice" o "pos", "origen" (si aplica), "item", "estrato", "id", "titulo", "clase", "uso", "lados", "separacion", "circularidad", "motivo", "solo_titulo", "codificador"}`. Guarda tras cada lote.
