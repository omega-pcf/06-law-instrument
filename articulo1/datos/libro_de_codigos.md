# Libro de códigos — muestras de la parte extensiva (v1, 30 oct 2026)

Unidad: un registro de OpenAlex (título y resumen). Se codifica cada registro de la muestra de su dimensión. Si no hay resumen, se codifica por título y se marca `solo_titulo: true`.

## Clases

| Código | Clase | Criterio |
|---|---|---|
| P | Pertinente | El trabajo trata como tema el objeto de la dimensión (ver abajo). No basta con que use el término. |
| C | Conceptual interno | Solo en la dimensión ontológica: trata un problema conceptual de la física (tiempo, independencia de fondo, emergencia del espacio-tiempo, cuantización) con métodos de la física, sin discusión filosófica explícita. |
| T | Técnico | Usa el término en sentido técnico de la física o la matemática, o el tema es otro. |
| N | No académico | Texto autopublicado o especulativo, sin aparato académico reconocible, o ajeno al campo (p. ej., consciencia, religión, astrología). |

## Objeto de cada dimensión (para la clase P)

- **Selección de vacío:** el paisaje de vacíos, la selección antrópica, el multiverso, el ajuste fino o el swampland como problema (en física o en filosofía).
- **Metodológica:** la evaluación de teorías: contrastabilidad, falsación, evaluación no empírica, criterios de elección de teorías.
- **Ontológica (P):** qué existe según la teoría, discutido filosóficamente (ontología del espacio-tiempo, funcionalismo, sustantivismo/relacionismo, estatus de entidades).
- **Metafísica (kantiana):** condiciones de posibilidad del conocimiento físico, lo a priori, Kant o el neokantismo aplicados a la física, la metafísica de la ciencia.
- **Epistemológica:** el conocimiento científico como objeto: realismo/antirrealismo, subdeterminación, confirmación, justificación, realismo estructural.
- **Representacional:** la relación entre la matemática (o el modelo) y lo que representa como problema: representación científica, aplicabilidad o eficacia de la matemática, explicación matemática, estatus de la estructura matemática.
- **Formativa e institucional:** la comunidad, la formación, las instituciones, la historia o la sociología de la disciplina como tema.

## Registro
Para cada registro: `id`, `dimension`, `clase` (P/C/T/N), `motivo` (una frase), `solo_titulo`, `codificador`.

Codificador 1: modelo de lenguaje (Claude), siguiendo este libro de códigos. Codificador 2: pendiente (humano), sobre una submuestra; acuerdo con alfa de Krippendorff.

## Nota de aplicación (30 oct 2026)
El libro de códigos no se modifica después de ver los datos. En selección de vacío, la clase P incluye el paisaje tratado como problema «en física o en filosofía»; por eso entran trabajos técnicos sobre el paisaje. Esta amplitud se reporta como límite y se somete al codificador 2; no se recodifica.
