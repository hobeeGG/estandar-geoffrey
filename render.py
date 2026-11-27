"""HTML -> PDF de una sola hoja continua, con comprobaciones del estándar."""
import os
import shutil

from playwright.sync_api import sync_playwright

from tokens import FONT_MIN_PX, FONT_MAX_PX, PAGE_WIDTH_PX


def _chrome_path():
    env = os.environ.get("CHROME_PATH")
    if env:
        return env
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        p = shutil.which(c)
        if p:
            return p
    return None  # usa el Chromium de Playwright


def html_a_pdf(html, salida):
    """Genera el PDF con ancho fijo y alto ajustado al contenido. Devuelve un dict con el control de calidad."""
    with sync_playwright() as p:
        kwargs = {"args": ["--no-sandbox"]}
        chrome = _chrome_path()
        if chrome:
            kwargs["executable_path"] = chrome
        b = p.chromium.launch(**kwargs)
        pg = b.new_page(viewport={"width": PAGE_WIDTH_PX, "height": 1000})
        pg.set_content(html, wait_until="load")
        pg.evaluate("document.fonts.ready")
        tamanos = pg.evaluate("""() => {
          const s = new Set();
          document.querySelectorAll('.page *').forEach(e => {
            const t = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
            if (t) s.add(parseFloat(getComputedStyle(e).fontSize));
          });
          return [...s].sort((a,b)=>a-b);
        }""")
        fuente_ok = pg.evaluate("document.fonts.check('12px Sora')")
        alto = pg.evaluate("Math.ceil(document.querySelector('.page').getBoundingClientRect().height)")
        enlaces = pg.evaluate("document.querySelectorAll('.page a[href]').length")
        pg.pdf(path=salida, width=f"{PAGE_WIDTH_PX}px", height=f"{alto + 1}px", print_background=True,
               margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        b.close()

    fuera = [t for t in tamanos if t < FONT_MIN_PX or t > FONT_MAX_PX]
    if fuera:
        raise ValueError(f"Tamaños de letra fuera del estándar ({FONT_MIN_PX}-{FONT_MAX_PX} px): {fuera}")
    if not fuente_ok:
        raise RuntimeError("La fuente Sora no cargó")
    return {"alto_px": alto, "tamanos_px": tamanos, "enlaces": enlaces, "salida": salida}
