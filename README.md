# Estándar visual Geoffrey Vásquez

Plantilla generadora de la ficha de delimitación del tema y guía de diseño.

## Requisitos
- Python 3.10 o superior
- `pip install playwright` y un navegador Chromium o Google Chrome
  (si Chrome no está en el PATH, defina la variable `CHROME_PATH`)

## Generar una ficha
    python ficha_delimitacion.py ejemplos/caso1_relacional.json salida/ficha.pdf

El JSON describe el perfil, el tema, las variables, la metodología, la población, los instrumentos, los antecedentes, los autores base y el veredicto. Hay dos ejemplos en `ejemplos/`:
- `caso1_relacional.json`: dos variables, viable con ajustes.
- `caso2_univariable_no_viable.json`: una variable, población por debajo del mínimo, sin instrumento y no viable.

Si `"ejemplo": true`, la ficha lleva el rótulo de datos ilustrativos. Quítelo en fichas reales.

## Generar la guía de diseño
    python guia_diseno.py salida/guia_diseno.pdf

## Archivos
- `tokens.py`: paleta, tamaños, marca y enlaces (único lugar para cambiarlos)
- `icons.py`: íconos vectoriales
- `styles.py`: hoja de estilos con Sora incrustada
- `components.py`: componentes reutilizables
- `render.py`: HTML a PDF de una hoja, con comprobación de letra de 10 a 15 px
- `ficha_delimitacion.py`: la ficha
- `guia_diseno.py` y `GUIA_DISENO.md`: la guía
- `assets/`: fuentes Sora y logo
