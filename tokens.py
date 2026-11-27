"""Tokens de diseño del estándar visual de Geoffrey Vásquez (tomados de geoffreytesis.com)."""

# Neutros
GRAPHITE = "#15181D"   # fondo del encabezado
INK = "#25282E"        # texto principal
MUTED = "#62656A"      # texto secundario
LINE = "#E6E6E4"       # bordes y separadores
CANVAS = "#FAFAFA"     # fondo de la hoja

# Acentos
BLUE, BLUE_SOFT = "#256CC9", "#E8F4FC"        # acento principal
VIOLET, VIOLET_SOFT = "#6943DF", "#EFE9FD"    # acento secundario (variable 2, nacionales)

# Estados (solo para significado, nunca decorativos)
GREEN, GREEN_SOFT = "#168335", "#E5F8EB"      # cumple, validado, WhatsApp
YELLOW, YELLOW_SOFT = "#93620F", "#FFF7DC"    # viable con ajustes, advertencia
RED, RED_SOFT = "#C23B33", "#FCEBEA"          # no viable, por debajo del mínimo

# Tipografía
FONT = "Sora"
FONT_MIN_PX = 10
FONT_MAX_PX = 15

# Hoja
PAGE_WIDTH_PX = 600

# Marca
BRAND_NAME = "Geoffrey Vásquez"
BRAND_ROLE = "Asesor de investigación"
WEB = "https://geoffreytesis.com/"
WEB_LABEL = "geoffreytesis.com"
WHATSAPP_NUMBER = "51926890480"
IG = "https://www.instagram.com/geoffreytesis"
FB = "https://www.facebook.com/geoffreytesis"
TT = "https://www.tiktok.com/@geoffreytesis"
MAIL = "mailto:contacto@geoffreytesis.com"


def whatsapp_link(message: str) -> str:
    from urllib.parse import quote
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"
