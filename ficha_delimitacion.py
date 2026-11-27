"""Genera la ficha de delimitación del tema (PDF de una hoja) a partir de un JSON.

Uso:  python ficha_delimitacion.py datos.json salida.pdf
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from tokens import *  # noqa: F401,F403
from icons import ic
from styles import css
from components import (esc, hero, sec, chip, tag, meta, antecedente, tarjeta_instrumento,
                        tarjeta_autor, footer, documento)
from render import html_a_pdf

PERFIL = [  # clave, etiqueta, ícono
    ("grado", "Grado", "grado"),
    ("carrera", "Carrera o programa", "carrera"),
    ("tipo_trabajo", "Tipo de trabajo", "trabajo"),
    ("tipo_estudio", "Tipo de estudio", "estudio"),
    ("poblacion_contexto", "Población y contexto", "personas"),
    ("acceso", "Acceso a la población", "candado"),
    ("instrumento_estandarizado", "Instrumento estandarizado", "escudo"),
    ("tecnica", "Técnica de recolección", "tablero"),
]
METAS = [("tipo", "Tipo"), ("diseno", "Diseño"), ("nivel", "Nivel"),
         ("enfoque", "Enfoque"), ("temporalidad", "Temporalidad"), ("tecnica", "Técnica")]
COLORES = [(BLUE, BLUE_SOFT), (VIOLET, VIOLET_SOFT)]  # variable 1, variable 2


def _variables(d):
    vs = d["variables"]
    if len(vs) == 1:
        v = vs[0]
        return (f'<div class="vars solo"><div class="var" style="background:{BLUE}">'
                f'<div class="k">{esc(v.get("rol", "Variable"))}</div><div class="n">{esc(v["nombre"])}</div></div></div>')
    v1, v2 = vs[0], vs[1]
    flecha = ('<path d="M6 13h58M57 6l7 7-7 7"/>' if d.get("flecha") == "simple"
              else '<path d="M6 13h58M13 6l-7 7 7 7M57 6l7 7-7 7"/>')
    rel = esc(d.get("relacion", d["metodologia"].get("nivel", "")))
    return (f'<div class="vars">'
            f'<div class="var" style="background:{BLUE}"><div class="k">{esc(v1.get("rol", "Variable 1"))}</div><div class="n">{esc(v1["nombre"])}</div></div>'
            f'<div class="rel"><svg width="48" height="18" viewBox="0 0 70 26" fill="none" stroke="{MUTED}" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round">{flecha}</svg><div>{rel}</div></div>'
            f'<div class="var" style="background:{VIOLET}"><div class="k">{esc(v2.get("rol", "Variable 2"))}</div><div class="n">{esc(v2["nombre"])}</div></div>'
            f'</div>')


def _poblacion(p):
    est, mini = float(p["estimada"]), float(p["minimo"])
    cumple = est >= mini
    escala = max(est, mini)
    ancho = est / escala * 100
    marca = mini / escala * 100
    est_txt = f'{int(est):,}'.replace(",", " ")
    badge = (f'<span class="ok">{ic("check", 13, GREEN, 2.6)} Cumple el mínimo</span>' if cumple
             else f'<span class="ok no">{ic("alerta", 13, RED, 2.2)} Por debajo del mínimo</span>')
    nota = f'<div class="nota">{esc(p["nota"])}</div>' if p.get("nota") else ""
    # la etiqueta del mínimo no debe salirse de la tarjeta
    if marca > 75:
        pos = "left:auto;right:-1px;transform:none"
    elif marca < 12:
        pos = "left:-1px;transform:none"
    else:
        pos = ""
    return (f'<div class="card"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:12px">'
            f'<div><div class="lab">Población estimada</div><div class="big">{est_txt} <small>{esc(p.get("unidad", "participantes"))}</small></div></div>'
            f'{badge}</div>'
            f'<div class="track"><div class="fill{"" if cumple else " low"}" style="width:{ancho:.2f}%"></div>'
            f'<div class="mark" style="left:{marca:.2f}%"><span style="{pos}">Mínimo exigido: {int(mini)}</span></div></div>'
            f'<div style="display:flex;justify-content:space-between;font-size:10px;color:{MUTED};font-weight:600"><span>0</span><span>{int(escala)}</span></div>'
            f'{nota}</div>')


def _veredicto(v):
    nivel = v["nivel"]  # viable | con_ajustes | no_viable
    clases = {"viable": "on-green", "con_ajustes": "on-yellow", "no_viable": "on-red"}
    nombres = [("viable", "Viable"), ("con_ajustes", "Viable con ajustes"), ("no_viable", "No viable")]
    pasos = "".join(f'<div class="step {clases[k] if k == nivel else ""}">{n}</div>' for k, n in nombres)
    html = f'<div class="scale">{pasos}</div>'
    ajustes = v.get("ajustes") or []
    if ajustes and nivel != "viable":
        color = "yellow" if nivel == "con_ajustes" else "red"
        titulo = "AJUSTES PROPUESTOS" if nivel == "con_ajustes" else "QUÉ HACER A CONTINUACIÓN"
        icono = ic("alerta", 14, YELLOW if nivel == "con_ajustes" else RED)
        flecha = ic("flecha", 14, YELLOW if nivel == "con_ajustes" else RED, 2.2)
        items = "".join(f"<li>{flecha}<span>{esc(a)}</span></li>" for a in ajustes)
        html += f'<div class="adj {color}"><h4>{icono} {titulo}</h4><ul>{items}</ul></div>'
    return html


def construir_html(d):
    n = iter(range(1, 20))
    perfil = "".join(chip(ic_, lab, d["perfil"][k]) for k, lab, ic_ in PERFIL if d["perfil"].get(k))
    metas = "".join(meta(lab, d["metodologia"][k]) for k, lab in METAS if d["metodologia"].get(k))

    inst = "".join(tarjeta_instrumento(i, *COLORES[min(idx, 1)]) for idx, i in enumerate(d["instrumentos"]))
    inst_cols = "grid2" if len(d["instrumentos"]) > 1 else "grid1"

    ants = d["antecedentes"]
    min_ant = 5

    def columna(titulo, icono, lista, fg, bg):
        cuerpo = "".join(antecedente(a, fg, bg) for a in lista)
        if d.get("ejemplo"):
            aviso = f'Se muestran {len(lista)}; en la ficha real, mínimo {min_ant}.'
        elif len(lista) < min_ant:
            aviso = f'Hay {len(lista)}; el mínimo es {min_ant}.'
        else:
            aviso = ""
        aviso = f'<div class="count">{aviso}</div>' if aviso else ""
        return (f'<div><div class="colh"><span class="ico" style="color:{fg};background:{bg}">{ic(icono, 14)}</span>{titulo}</div>'
                f'{cuerpo}{aviso}</div>')

    antecedentes = (columna("Internacionales", "globo", ants["internacionales"], BLUE, BLUE_SOFT) +
                    columna("Nacionales", "pin", ants["nacionales"], VIOLET, VIOLET_SOFT))

    autores = "".join(tarjeta_autor(a, *COLORES[min(idx, 1)]) for idx, a in enumerate(d["autores_base"]))
    autores_cols = "grid2" if len(d["autores_base"]) > 1 else "grid1"

    mensaje = d.get("mensaje_whatsapp", "Hola, Geoffrey. Revisé mi ficha de delimitación del tema y quisiera comentarla.")
    nota = ("Ejemplo con datos ilustrativos · instrumentos, autores y enlaces son marcadores de posición"
            if d.get("ejemplo") else None)

    cuerpo = (
        hero("Ficha de delimitación del tema", "Del perfil del investigador a la viabilidad del tema", mensaje, nota)
        + '<div class="wrap">'
        + sec(next(n), "Perfil del investigador") + f'<div class="grid2">{perfil}</div>'
        + sec(next(n), "Tema tentativo") + f'<div class="tema">{esc(d["tema"])}</div>'
        + sec(next(n), "Variables y metodología") + _variables(d) + f'<div class="metas">{metas}</div>'
        + sec(next(n), "Población y muestra") + _poblacion(d["poblacion"])
        + sec(next(n), "Instrumentos") + f'<div class="{inst_cols}">{inst}</div>'
        + sec(next(n), "Antecedentes") + f'<div class="grid2">{antecedentes}</div>'
        + sec(next(n), "Autores base") + f'<div class="{autores_cols}">{autores}</div>'
        + sec(next(n), "Veredicto") + _veredicto(d["veredicto"])
        + "</div>" + footer(d.get("fecha", ""))
    )
    return documento(css(), cuerpo)


def generar(datos, salida):
    return html_a_pdf(construir_html(datos), salida)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Uso: python ficha_delimitacion.py datos.json salida.pdf")
    datos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    r = generar(datos, sys.argv[2])
    print(f"OK {r['salida']} | alto {r['alto_px']} px | letra {r['tamanos_px']} | enlaces {r['enlaces']}")
