"""Componentes reutilizables del estándar. Todo texto que viene de datos se escapa."""
import re
from html import escape as _esc
from pathlib import Path

from tokens import *  # noqa: F401,F403
from icons import ic
import tokens as T

ASSETS = Path(__file__).parent / "assets"


def esc(x):
    return _esc(str(x), quote=True)


def logo_svg():
    svg = (ASSETS / "geoffrey-signature.svg").read_text()
    svg = re.sub(r"<\?xml.*?\?>", "", svg)
    return svg.replace("<svg ", '<svg class="logo" ', 1)


def pill(href, icon, text, cls=""):
    return f'<a class="pill {cls}" href="{esc(href)}">{ic(icon, 13)}<span>{esc(text)}</span></a>'


def hero(titulo, subtitulo, mensaje_whatsapp, nota=None):
    """Encabezado de marca: logo, web, título y enlaces. El título no incluye el tema del estudio."""
    pills = "".join([
        pill(T.whatsapp_link(mensaje_whatsapp), "whatsapp", "WhatsApp", "wa"),
        pill(T.IG, "instagram", "Instagram"),
        pill(T.FB, "facebook", "Facebook"),
        pill(T.TT, "tiktok", "TikTok"),
        pill(T.MAIL, "correo", "Correo"),
    ])
    badge = f'<span class="badge">{esc(nota)}</span>' if nota else ""
    return f"""<div class="hero">
 <div class="top">
  <a class="brand" href="{T.WEB}">{logo_svg()}<div><b>{esc(T.BRAND_NAME)}</b><span>{esc(T.BRAND_ROLE)}</span></div></a>
  <a class="web" href="{T.WEB}">{ic("globo", 13)} {esc(T.WEB_LABEL)}</a>
 </div>
 <h1>{esc(titulo)}</h1>
 <p>{esc(subtitulo)}</p>
 <div class="pills">{pills}</div>
 {badge}
</div>"""


def sec(n, titulo):
    return f'<div class="sec"><span class="num">{esc(n)}</span><h2>{esc(titulo)}</h2><span class="rule"></span></div>'


def chip(icon, label, value):
    return (f'<div class="chip"><span class="ico">{ic(icon, 16)}</span>'
            f'<div><div class="lab">{esc(label)}</div><div class="val">{esc(value)}</div></div></div>')


def tag(text, bg=BLUE_SOFT, fg=BLUE):
    return f'<span class="tag" style="color:{fg};background:{bg}">{esc(text)}</span>'


def meta(label, value):
    return f'<div class="meta"><div class="lab">{esc(label)}</div><div class="val">{esc(value)}</div></div>'


def enlace(href, texto, color, size=11):
    """Enlace con ícono. Si no hay URL, queda como texto sin hipervínculo."""
    inner = f'{ic("enlace", size, color)} {esc(texto)}'
    if href:
        return f'<a class="link" style="color:{color}" href="{esc(href)}">{inner}</a>'
    return f'<div class="link" style="color:{color}">{inner}</div>'


def antecedente(a, fg, bg):
    return (f'<div class="ant" style="border-left-color:{fg}"><div class="ant-top"><b>{esc(a["autor"])}</b>{tag(a["lugar"], bg, fg)}</div>'
            f'<div class="small">{esc(a["variables"])}</div><div class="small muted">{esc(a["metodologia"])}</div>'
            f'{enlace(a.get("enlace"), "Enlace", fg)}</div>')


def tarjeta_instrumento(i, fg, bg):
    if i.get("sin_instrumento"):
        nota = esc(i.get("nota", "No se encontró instrumento estandarizado en Perú que cumpla los criterios."))
        return (f'<div class="card inst">{tag(i["variable"], bg, fg)}<h3>Sin instrumento estandarizado</h3>'
                f'<div class="valid">{ic("alerta", 15, YELLOW)} <span>{nota}</span></div></div>')
    tags = "".join(tag(t) for t in [i["tipo"], f'{i["dimensiones"]} dimensiones', f'{i["items"]} ítems'])
    btn = ""
    if i.get("enlace"):
        btn = f'<a class="btn" href="{esc(i["enlace"])}">{ic("enlace", 12, BLUE)} Estudio de validación</a>'
    else:
        btn = f'<span class="btn">{ic("enlace", 12, BLUE)} Estudio de validación</span>'
    return (f'<div class="card inst">{tag(i["variable"], bg, fg)}<h3>{esc(i["nombre"])}</h3>'
            f'<div class="tags">{tags}</div>'
            f'<div class="valid">{ic("escudo", 15, GREEN)} Validado en Perú · {esc(i["validacion"])}</div>{btn}</div>')


def tarjeta_autor(a, fg, bg):
    return (f'<div class="card">{tag(a["variable"], bg, fg)}'
            f'<div class="nodes"><div class="node" style="background:{bg};color:{fg}">{esc(a["clasico"])}</div>'
            f'<div class="join" style="background:{fg}"></div>'
            f'<div class="node" style="background:{fg};color:#fff">{esc(a["actualizador"])}</div></div>'
            f'{enlace(a.get("enlace"), "Fuente", fg)}</div>')


def footer(fecha):
    return (f'<div class="foot"><span>Ficha de delimitación del tema · {esc(fecha)}</span>'
            f'<a href="{T.WEB}">{esc(T.WEB_LABEL)}</a></div>')


def documento(css_text, cuerpo):
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css_text}</style></head>'
            f'<body><div class="page">{cuerpo}</div></body></html>')
