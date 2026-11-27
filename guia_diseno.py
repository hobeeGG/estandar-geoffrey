"""Genera la guía de diseño visual (PDF de una hoja) con el mismo estándar que documenta.

Uso:  python guia_diseno.py salida.pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from tokens import *  # noqa: F401,F403
from icons import ic, ICONS
from styles import css
from components import (esc, hero, sec, chip, tag, meta, antecedente, tarjeta_autor, footer, documento)
from render import html_a_pdf

PALETA = [
    ("Grafito", GRAPHITE, "Fondo del encabezado"),
    ("Tinta", INK, "Texto principal"),
    ("Gris texto", MUTED, "Texto secundario y etiquetas"),
    ("Línea", LINE, "Bordes y separadores"),
    ("Lienzo", CANVAS, "Fondo de la hoja"),
    ("Azul", BLUE, "Acento principal: números, etiquetas, barra, tema"),
    ("Azul suave", BLUE_SOFT, "Fondo de etiquetas e íconos azules"),
    ("Violeta", VIOLET, "Acento secundario: variable 2 y antecedentes nacionales"),
    ("Violeta suave", VIOLET_SOFT, "Fondo de etiquetas violetas"),
    ("Verde", GREEN, "Cumple, validado, WhatsApp"),
    ("Amarillo", YELLOW, "Viable con ajustes, advertencia"),
    ("Rojo", RED, "No viable, por debajo del mínimo"),
]

TIPOS = [
    ("Título del documento", "15 px · Bold", "font-size:15px;font-weight:700"),
    ("Título de sección", "14 px · Bold", "font-size:14px;font-weight:700"),
    ("Tema tentativo", "14 px · SemiBold", "font-size:14px;font-weight:600"),
    ("Valores y nombres", "12 a 13 px · SemiBold", "font-size:12.5px;font-weight:600"),
    ("Texto corrido", "11 a 12 px · Regular", "font-size:12px;font-weight:400"),
    ("Etiquetas (mayúsculas)", "10 px · SemiBold", "font-size:10px;font-weight:600;letter-spacing:.03em;text-transform:uppercase;color:%s" % MUTED),
    ("Notas y secundarios", "10 a 10.5 px · Regular", "font-size:10.5px;font-weight:400;color:%s" % MUTED),
]

REGLAS = [
    "Una sola hoja continua de 600 px de ancho; el alto se ajusta al contenido. Nunca se parte en páginas.",
    "Tipografía Sora en todo el documento, incrustada en el PDF. Tamaños de 10 a 15 px, sin excepción.",
    "Nada de tablas planas: la información va en tarjetas, etiquetas, barras y escalas.",
    "El azul es el acento principal. El violeta solo distingue la variable 2 y los antecedentes nacionales.",
    "Verde, amarillo y rojo solo expresan estado (cumple, ajustes, no viable). Nunca decoran.",
    "Íconos propios de trazo redondeado, sin emojis ni imágenes de stock.",
    "Todos los enlaces son clicables: marca, redes, estudios de validación y fuentes.",
    "Los datos de ejemplo siempre se rotulan como ilustrativos. No se inventan fuentes ni instrumentos.",
]


def construir_html():
    n = iter(range(1, 20))

    paleta = "".join(
        f'<div class="c"><i style="background:{h}"></i><div><b>{esc(nombre)}</b><code>{h}</code><p>{esc(uso)}</p></div></div>'
        for nombre, h, uso in PALETA)

    tipos = "".join(
        f'<div class="r"><div style="{estilo}">{esc(nombre)}</div><span>{esc(medida)}</span></div>'
        for nombre, medida, estilo in TIPOS)

    reglas = "".join(f"<li>{esc(r)}</li>" for r in REGLAS)

    componentes = f"""
<div class="lab" style="margin-bottom:6px">Tarjeta de dato</div>
<div class="grid2">{chip("carrera", "Carrera o programa", "Enfermería")}{chip("candado", "Acceso a la población", "Ya lo tiene")}</div>
<div class="lab" style="margin:14px 0 6px">Dato de metodología</div>
<div class="metas" style="margin-top:0">{meta("Nivel", "Relacional")}{meta("Enfoque", "Cuantitativo")}{meta("Temporalidad", "Transversal")}</div>
<div class="lab" style="margin:14px 0 6px">Etiquetas</div>
<div style="display:flex;gap:6px;flex-wrap:wrap">{tag("Escala")}{tag("3 dimensiones")}{tag("Variable 2", VIOLET_SOFT, VIOLET)}{tag("Cumple", GREEN_SOFT, GREEN)}{tag("Advertencia", YELLOW_SOFT, YELLOW)}{tag("Por debajo", RED_SOFT, RED)}</div>
<div class="lab" style="margin:14px 0 6px">Botón y estado</div>
<div style="display:flex;gap:10px;align-items:center"><span class="btn">{ic("enlace", 12, BLUE)} Estudio de validación</span><span class="ok">{ic("check", 13, GREEN, 2.6)} Cumple el mínimo</span><span class="ok no">{ic("alerta", 13, RED, 2.2)} Por debajo del mínimo</span></div>
<div class="lab" style="margin:14px 0 6px">Antecedente y autores base</div>
<div class="grid2">
 <div>{antecedente({"autor": "Autor et al., 2023", "lugar": "España", "variables": "Variables del estudio", "metodologia": "Relacional, transversal", "enlace": ""}, BLUE, BLUE_SOFT)}</div>
 <div>{tarjeta_autor({"variable": "Variable 1", "clasico": "Autor clásico", "actualizador": "Autor que lo actualiza", "enlace": ""}, BLUE, BLUE_SOFT)}</div>
</div>
<div class="lab" style="margin:14px 0 6px">Escala de veredicto</div>
<div class="scale"><div class="step on-green">Viable</div><div class="step on-yellow">Viable con ajustes</div><div class="step on-red">No viable</div></div>
<div class="lab" style="margin:14px 0 6px">Barra de población (cumple y no cumple)</div>
<div class="card" style="padding:6px 14px 10px">
 <div class="track" style="margin:26px 0 8px"><div class="fill" style="width:100%"></div><div class="mark" style="left:16.67%"><span>Mínimo exigido: 50</span></div></div>
 <div class="track" style="margin:26px 0 8px"><div class="fill low" style="width:64%"></div><div class="mark" style="left:100%"><span style="left:auto;right:-1px;transform:none">Mínimo exigido: 50</span></div></div>
</div>
"""

    iconos = "".join(f'<div>{ic(k, 20)}{esc(k)}</div>' for k in ICONS)

    uso = f"""<ul class="rules">
<li>Datos de la ficha en un archivo JSON (ver la carpeta ejemplos).</li>
<li>python ficha_delimitacion.py datos.json salida.pdf</li>
<li>El generador comprueba automáticamente que la letra esté entre 10 y 15 px y que Sora haya cargado; si algo falla, se detiene y avisa.</li>
<li>Los colores, la marca y los enlaces se cambian en un único lugar: tokens.py.</li>
</ul>"""

    cuerpo = (
        hero("Guía de diseño", "Estándar visual de los documentos de Geoffrey Vásquez",
             "Hola, Geoffrey. Quisiera comentar mi ficha de delimitación del tema.")
        + '<div class="wrap">'
        + sec(next(n), "Principios") + f'<ul class="rules">{reglas}</ul>'
        + sec(next(n), "Paleta (tomada de geoffreytesis.com)") + f'<div class="sw">{paleta}</div>'
        + sec(next(n), "Tipografía: Sora") + f'<div class="typo">{tipos}</div>'
        + sec(next(n), "Componentes") + componentes
        + sec(next(n), "Íconos") + f'<div class="iconsg">{iconos}</div>'
        + sec(next(n), "Cómo se usa") + uso
        + "</div>" + footer("26/11/2026").replace("Ficha de delimitación del tema", "Guía de diseño")
    )
    return documento(css(), cuerpo)


if __name__ == "__main__":
    salida = sys.argv[1] if len(sys.argv) > 1 else "guia_diseno.pdf"
    r = html_a_pdf(construir_html(), salida)
    print(f"OK {r['salida']} | alto {r['alto_px']} px | letra {r['tamanos_px']} | enlaces {r['enlaces']}")
