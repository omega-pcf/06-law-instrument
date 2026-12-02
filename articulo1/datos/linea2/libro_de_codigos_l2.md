# Libro de códigos — línea 2 (v1, 30 oct 2026; aprobado por Jorge)

Unidad: un registro de OpenAlex (título, resumen, palabras clave). Cada registro de la muestra de una relación se codifica en dos pasos.

## Paso 1. Pertinencia
| Código | Criterio |
|---|---|
| R | El trabajo establece o usa una relación entre un objeto de la gravedad cuántica, la teoría de cuerdas, AdS/CFT o los agujeros negros y un objeto del género matemático de la relación. |
| T | El término aparece de paso, en otro sentido, o el tema es otro (incluida la holografía óptica). |
| N | No académico: autopublicado, especulativo sin aparato reconocible, o ajeno al campo. |

## Paso 2. Solo para R (criterios de la metodología, §2.3)
| Campo | Valores | Criterio | PC |
|---|---|---|---|
| `uso` | técnica / estructura | Técnica: el objeto matemático es un instrumento de cálculo; no se afirma qué representa. Estructura: la teoría afirma que lo físico tiene esa forma, o identifica el objeto físico con el matemático. | PC4 |
| `lados` | física / matemática / dos | Desde qué disciplina se nombra la relación: el trabajo es de física (o se publica en física) y usa la matemática; es de matemática y usa la física como motivación; o identifica explícitamente el mismo objeto en las dos. | PC5 |
| `separacion` | sí / no | Invoca una separación demostrada entre géneros (Frobenius–Hurwitz, Gödel, Tarski, Lawvere, irresolubilidad) como límite. | PC7 |
| `circularidad` | sí / no | Plantea la circularidad o la autorreferencia como obstáculo. | PC8 |

Registro: `id`, `relacion`, `clase`, `uso`, `lados`, `separacion`, `circularidad`, `motivo` (una frase específica), `solo_titulo`, `codificador`.
Ausencias (PC6): una relación esperada sin registros R se reporta con su alcance (0/n acota la proporción).
