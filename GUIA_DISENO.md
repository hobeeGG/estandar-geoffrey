# Guía de diseño: estándar visual de Geoffrey Vásquez

Versión de texto de `salida/guia_diseno.pdf`. Los valores viven en `tokens.py`; si cambian allí, cambian en todos los documentos.

## Principios
1. Una sola hoja continua de 600 px de ancho; el alto se ajusta al contenido. Nunca se parte en páginas.
2. Tipografía Sora en todo el documento, incrustada en el PDF. Tamaños de 10 a 15 px, sin excepción.
3. Nada de tablas planas: la información va en tarjetas, etiquetas, barras y escalas.
4. El azul es el acento principal. El violeta solo distingue la variable 2 y los antecedentes nacionales.
5. Verde, amarillo y rojo solo expresan estado (cumple, ajustes, no viable). Nunca decoran.
6. Íconos propios de trazo redondeado, sin emojis ni imágenes de stock.
7. Todos los enlaces son clicables: marca, redes, estudios de validación y fuentes.
8. Los datos de ejemplo siempre se rotulan como ilustrativos. No se inventan fuentes ni instrumentos.

## Paleta (tomada de geoffreytesis.com)
| Nombre | Hex | Uso |
|---|---|---|
| Grafito | #15181D | Fondo del encabezado |
| Tinta | #25282E | Texto principal |
| Gris texto | #62656A | Texto secundario y etiquetas |
| Línea | #E6E6E4 | Bordes y separadores |
| Lienzo | #FAFAFA | Fondo de la hoja |
| Azul | #256CC9 | Acento principal: números, etiquetas, barra, tema |
| Azul suave | #E8F4FC | Fondo de etiquetas e íconos azules |
| Violeta | #6943DF | Variable 2 y antecedentes nacionales |
| Violeta suave | #EFE9FD | Fondo de etiquetas violetas |
| Verde | #168335 | Cumple, validado, WhatsApp |
| Amarillo | #93620F | Viable con ajustes, advertencia |
| Rojo | #C23B33 | No viable, por debajo del mínimo |

## Tipografía: Sora
| Elemento | Tamaño y peso |
|---|---|
| Título del documento | 15 px, Bold |
| Título de sección | 14 px, Bold |
| Tema tentativo | 14 px, SemiBold |
| Valores y nombres | 12 a 13 px, SemiBold |
| Texto corrido | 11 a 12 px, Regular |
| Etiquetas (mayúsculas) | 10 px, SemiBold |
| Notas y secundarios | 10 a 10.5 px, Regular |

## Encabezado de marca
Logo (firma en azul) con nombre y cargo, enlazados a la web; botón de la web; título del documento (sin el tema del estudio); botones a WhatsApp, Instagram, Facebook, TikTok y correo. El WhatsApp lleva un mensaje precargado.

## Componentes
Tarjeta de dato, dato de metodología, etiquetas, botón, estado (cumple o por debajo), antecedente, autores base (clásico y actualizador), barra de población con el mínimo marcado, escala de veredicto de tres niveles con caja de ajustes. Todos están en `components.py` y se ven en la guía PDF.

## Reglas de contenido de la ficha
- Instrumentos: solo test, escala, cuestionario, rúbrica, checklist o entrevista, validados en Perú; en una propuesta todos estandarizados o todos de creación propia, sin mezclar.
- Mínimos de población: exploratorio, descriptivo, relacional y explicativo causal, 50; predictivo y experimentales (pre, cuasi y puro), 15; aplicativo, 350. Si la universidad exige más, manda ese número.
- Antecedentes: al menos 5 internacionales y 5 nacionales; en los nacionales se indica la ciudad del estudio.
- Veredicto: viable, viable con ajustes o no viable.
