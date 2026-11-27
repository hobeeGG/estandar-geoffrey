"""Hoja de estilos del estándar. Incrusta Sora para que el PDF se vea igual en cualquier equipo."""
import base64
from pathlib import Path

from tokens import *  # noqa: F401,F403

ASSETS = Path(__file__).parent / "assets"


def _font_face():
    out = []
    for w in (400, 600, 700):
        data = base64.b64encode((ASSETS / "fonts" / f"sora-latin-{w}-normal.woff").read_bytes()).decode()
        out.append(f"@font-face{{font-family:'Sora';font-weight:{w};src:url(data:font/woff;base64,{data}) format('woff');}}")
    return "".join(out)


def css():
    return _font_face() + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:{CANVAS};font-family:'Sora',sans-serif;color:{INK};width:{PAGE_WIDTH_PX}px;font-size:12px}}
a{{color:inherit;text-decoration:none}}
.page{{width:{PAGE_WIDTH_PX}px;padding-bottom:20px}}
.hero{{background:radial-gradient(circle at 74% 28%, {BLUE}33, transparent 38%), linear-gradient(145deg,#191C22,{GRAPHITE} 58%);color:#fff;padding:24px 28px 22px}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.brand{{display:flex;align-items:center;gap:10px}}
.logo{{width:34px;height:auto}}
.brand b{{display:block;font-size:13px;font-weight:700}}
.brand span{{display:block;font-size:10px;color:#9AA3B2;margin-top:2px}}
.web{{display:inline-flex;gap:6px;align-items:center;font-size:11px;font-weight:600;padding:6px 11px;border-radius:999px;border:1px solid #FFFFFF33;color:#fff}}
.hero h1{{font-size:15px;line-height:1.3;font-weight:700;margin-top:22px}}
.hero p{{font-size:11px;margin-top:4px;color:#B5BCC9}}
.pills{{display:flex;flex-wrap:wrap;gap:7px;margin-top:16px}}
.pill{{display:inline-flex;gap:6px;align-items:center;font-size:10.5px;font-weight:600;padding:6px 10px;border-radius:999px;background:#FFFFFF14;border:1px solid #FFFFFF26;color:#fff}}
.pill.wa{{background:{GREEN};border-color:{GREEN}}}
.badge{{display:inline-block;margin-top:14px;font-size:10px;color:#9AA3B2}}
.wrap{{padding:0 28px}}
.sec{{display:flex;align-items:center;gap:9px;margin:24px 0 11px}}
.sec h2{{font-size:14px;font-weight:700}}
.num{{width:22px;height:22px;border-radius:50%;background:{BLUE};color:#fff;font-weight:700;font-size:11px;display:flex;align-items:center;justify-content:center;flex:none}}
.rule{{flex:1;height:1px;background:{LINE}}}
.grid2{{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}}
.grid1{{display:grid;grid-template-columns:1fr;gap:10px}}
.card{{background:#fff;border:1px solid {LINE};border-radius:12px;padding:14px}}
.chip{{background:#fff;border:1px solid {LINE};border-radius:11px;padding:10px 11px;display:flex;gap:9px;align-items:flex-start}}
.ico{{width:28px;height:28px;border-radius:8px;display:flex;align-items:center;justify-content:center;flex:none;color:{BLUE};background:{BLUE_SOFT}}}
.lab{{font-size:10px;color:{MUTED};font-weight:600;letter-spacing:.03em;text-transform:uppercase}}
.val{{font-size:12px;font-weight:600;margin-top:2px;line-height:1.35}}
.tema{{background:{BLUE};color:#fff;border-radius:12px;padding:16px 18px;font-size:14px;line-height:1.5;font-weight:600}}
.vars{{display:grid;grid-template-columns:1fr 72px 1fr;align-items:center;gap:4px}}
.vars.solo{{grid-template-columns:1fr}}
.var{{border-radius:12px;padding:13px 14px;color:#fff}}
.var .k{{font-size:10px;opacity:.85;font-weight:600;letter-spacing:.04em;text-transform:uppercase}}
.var .n{{font-size:13px;font-weight:700;margin-top:3px}}
.rel{{text-align:center;font-size:10px;font-weight:600;color:{MUTED}}}
.metas{{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin-top:10px}}
.meta{{background:#fff;border:1px solid {LINE};border-left:4px solid {BLUE};border-radius:9px;padding:9px 11px}}
.big{{font-size:15px;font-weight:700;line-height:1.2;margin-top:3px}}
.big small{{font-size:11px;font-weight:600;color:{MUTED}}}
.track{{position:relative;height:12px;border-radius:999px;background:{LINE};margin:30px 0 8px}}
.fill{{position:absolute;left:0;top:0;bottom:0;border-radius:999px;background:{BLUE}}}
.fill.low{{background:{RED}}}
.mark{{position:absolute;top:-7px;bottom:-7px;width:2px;background:{INK};border-radius:2px}}
.mark span{{position:absolute;left:50%;transform:translateX(-50%);top:-17px;font-size:10px;font-weight:700;white-space:nowrap}}
.ok{{display:inline-flex;align-items:center;gap:6px;background:{GREEN_SOFT};color:{GREEN};font-weight:700;font-size:11px;padding:6px 11px;border-radius:999px}}
.ok.no{{background:{RED_SOFT};color:{RED}}}
.nota{{font-size:10.5px;color:{MUTED};margin-top:8px;line-height:1.4}}
.tag{{display:inline-block;font-size:10px;font-weight:600;padding:3px 7px;border-radius:999px;white-space:nowrap}}
.inst h3{{font-size:12.5px;font-weight:700;margin:8px 0 9px;line-height:1.35}}
.tags{{display:flex;gap:4px;flex-wrap:wrap;margin-bottom:10px}}
.valid{{display:flex;gap:7px;align-items:center;font-size:11px;font-weight:600;margin-bottom:10px}}
.btn{{display:inline-flex;gap:6px;align-items:center;font-size:10.5px;font-weight:600;padding:6px 11px;border-radius:999px;border:1.3px solid {BLUE};color:{BLUE}}}
.colh{{display:flex;align-items:center;gap:8px;font-weight:700;font-size:12.5px;margin-bottom:9px}}
.colh .ico{{width:24px;height:24px}}
.ant{{background:#fff;border:1px solid {LINE};border-left:4px solid;border-radius:9px;padding:9px 11px;margin-bottom:8px}}
.ant-top{{display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:4px;font-size:11px}}
.small{{font-size:10.5px;line-height:1.4}}.muted{{color:{MUTED}}}
.link{{display:flex;gap:5px;align-items:center;font-size:10px;font-weight:600;margin-top:6px}}
.count{{font-size:10px;color:{MUTED};margin-top:2px}}
.nodes{{display:flex;align-items:center;margin:8px 0 10px}}
.node{{flex:1;border-radius:9px;padding:8px 9px;font-size:10.5px;font-weight:600;text-align:center}}
.join{{width:22px;height:2px;flex:none;background:{BLUE}}}
.scale{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.step{{border-radius:10px;padding:12px 8px;text-align:center;font-weight:700;font-size:12px;border:1.5px solid {LINE};color:#9A9DA3;background:#fff}}
.step.on-green{{background:{GREEN_SOFT};border-color:{GREEN};color:{GREEN};box-shadow:0 6px 16px #16833526}}
.step.on-yellow{{background:{YELLOW_SOFT};border-color:{YELLOW};color:{YELLOW};box-shadow:0 6px 16px #93620F26}}
.step.on-red{{background:{RED_SOFT};border-color:{RED};color:{RED};box-shadow:0 6px 16px #C23B3326}}
.adj{{border-radius:12px;padding:13px 14px;margin-top:10px;border:1px solid}}
.adj.yellow{{background:{YELLOW_SOFT};border-color:#EBD79A;color:{YELLOW}}}
.adj.red{{background:{RED_SOFT};border-color:#F0C4C1;color:{RED}}}
.adj h4{{font-size:10.5px;font-weight:700;margin-bottom:8px;display:flex;gap:6px;align-items:center;letter-spacing:.03em}}
.adj ul{{list-style:none}}
.adj li{{display:flex;gap:8px;align-items:flex-start;font-size:12px;line-height:1.45;margin-bottom:6px;color:{INK}}}
.foot{{margin:24px 28px 0;padding-top:12px;border-top:1px solid {LINE};display:flex;justify-content:space-between;align-items:center;font-size:10px;color:{MUTED}}}
.foot a{{color:{BLUE};font-weight:600}}
/* guía de diseño */
.sw{{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}}
.sw .c{{border-radius:11px;overflow:hidden;border:1px solid {LINE};background:#fff}}
.sw .c i{{display:block;height:44px}}
.sw .c div{{padding:8px 10px}}
.sw .c b{{display:block;font-size:11px}}
.sw .c code{{font-size:10px;color:{MUTED};font-family:'Sora',sans-serif}}
.sw .c p{{font-size:10px;color:{MUTED};margin-top:3px;line-height:1.35}}
.rules{{list-style:none}}
.rules li{{display:flex;gap:8px;align-items:flex-start;font-size:11.5px;line-height:1.5;margin-bottom:6px}}
.rules li:before{{content:"";width:6px;height:6px;border-radius:50%;background:{BLUE};margin-top:6px;flex:none}}
.typo{{background:#fff;border:1px solid {LINE};border-radius:12px;overflow:hidden}}
.typo .r{{display:flex;justify-content:space-between;align-items:baseline;padding:9px 14px;border-bottom:1px solid {LINE}}}
.typo .r:last-child{{border-bottom:0}}
.typo .r span{{font-size:10px;color:{MUTED}}}
.iconsg{{display:grid;grid-template-columns:repeat(6,1fr);gap:8px}}
.iconsg div{{background:#fff;border:1px solid {LINE};border-radius:10px;padding:10px 4px;text-align:center;font-size:10px;color:{MUTED}}}
.iconsg svg{{display:block;margin:0 auto 5px;color:{BLUE}}}
"""
