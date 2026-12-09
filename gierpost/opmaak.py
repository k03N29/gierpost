"""HTML voor de mail en de site. Alleen inline stijl in de mail (Gmail eet <style> op)."""
from html import escape

from .bronnen import BRONNEN
from .kalender import mooie_datum

ROOD = "#c0392b"
ZAND = "#f5f0e6"
ZEE = "#e6eef2"
INKT = "#2b2b2b"
SANS = "-apple-system,Segoe UI,Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"

GIERZWALUW_SVG = (
    '<svg viewBox="0 0 100 40" width="54" height="22" aria-hidden="true">'
    '<path fill="currentColor" d="M50 21 C42 14 24 7 2 9 C22 11 37 17 45 24 L42 32 L50 27 '
    'L58 32 L55 24 C63 17 78 11 98 9 C76 7 58 14 50 21 Z"/></svg>')


def _bronregel(sleutels, link_stijl):
    if not sleutels:
        return ""
    delen = []
    for s in sleutels:
        naam, url = BRONNEN[s]
        delen.append(f'<a href="{escape(url)}" style="{link_stijl}">{escape(naam)}</a>')
    return "Bron: " + "; ".join(delen)


def mail_html(e, live_regels, aftel, site_url, kaart_src, kop):
    link = f"color:{ROOD};text-decoration:underline"
    live = ""
    if live_regels:
        regels = "".join(f'<p style="margin:0 0 8px">{escape(r)}</p>' for r in live_regels)
        live = (f'<div style="margin:4px 26px 6px;padding:14px 16px 6px;background:{ZEE};'
                f'border-radius:8px;font:14px/1.5 {SANS};color:{INKT}">'
                f'<div style="font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;'
                f'color:#4f7f9e;margin-bottom:8px">Deze week, live</div>{regels}</div>')
    archief = (f' Alle edities: <a href="{escape(site_url)}" style="{link}">{escape(site_url)}</a>'
               if site_url else "")
    return f"""<!doctype html><html><body style="margin:0;padding:0;background:{ZAND}">
<div style="background:{ZAND};padding:24px 10px">
<div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:12px;overflow:hidden;color:{INKT}">
  <div style="padding:22px 26px 10px">
    <div style="font:600 12px/1.3 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{ROOD}">{escape(kop)}</div>
    <h1 style="font:700 26px/1.2 {SERIF};margin:8px 0 6px">{escape(e['titel'])}</h1>
    <div style="font:14px/1.4 {SANS};color:#666">Waar ze nu ongeveer zitten: <b style="color:{INKT}">{escape(e['regio_naam'])}</b></div>
  </div>
  <img src="{kaart_src}" alt="Kaartje: {escape(e['regio_naam'])}" width="560" style="display:block;width:100%;max-width:560px;height:auto;border:0">
  <div style="padding:18px 26px 8px;font:17px/1.6 {SERIF}">{escape(e['tekst'])}</div>
  {live}
  <div style="padding:14px 26px 4px;font:16px/1.55 {SERIF}"><b>Weetje.</b> {escape(e['weetje'])}</div>
  <div style="padding:2px 26px 12px;font:12px/1.5 {SANS};color:#888">{_bronregel(e['bron'], 'color:#888')}</div>
  <div style="padding:4px 26px 20px;font:14px/1.5 {SANS};color:#555">{escape(aftel)}</div>
  <div style="padding:14px 26px 18px;border-top:1px solid #eee;font:12px/1.5 {SANS};color:#999">
    Deze mail is automatisch geschreven en verstuurd door Pete's Gierpost, gemaakt door Koen met Claude.
    De route is een gemiddelde uit onderzoek met loggers, het weer is echt.{archief}
  </div>
</div></div></body></html>"""


def mail_tekst(e, live_regels, aftel, site_url, kop):
    delen = [kop, "", e["titel"].upper(), f"Waar ze nu ongeveer zitten: {e['regio_naam']}", "",
             e["tekst"], ""]
    if live_regels:
        delen += ["DEZE WEEK, LIVE"] + live_regels + [""]
    delen += [f"Weetje. {e['weetje']}"]
    for s in e["bron"]:
        naam, url = BRONNEN[s]
        delen.append(f"Bron: {naam} ({url})")
    delen += ["", aftel, "", "Automatisch geschreven en verstuurd door Pete's Gierpost, "
              "gemaakt door Koen met Claude."]
    if site_url:
        delen.append(f"Alle edities: {site_url}")
    return "\n".join(delen)


SITE_CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;background:{ZAND};color:{INKT};font:17px/1.6 {SERIF}}}
.kop{{max-width:720px;margin:0 auto;padding:40px 22px 10px;display:flex;align-items:center;gap:14px}}
.kop svg{{color:{ROOD};flex:none}}
.kop h1{{font:700 34px/1.1 {SERIF};margin:0}}
.kop p{{margin:4px 0 0;font:15px/1.4 {SANS};color:#6b6b6b}}
main{{max-width:720px;margin:0 auto;padding:10px 22px 60px}}
.kaart{{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.kaart .in{{padding:22px 26px}}
.label{{font:600 12px/1.3 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{ROOD}}}
.kaart h2{{font:700 28px/1.2 {SERIF};margin:8px 0 6px}}
.waar{{font:14px/1.4 {SANS};color:#666}}
.kaart img{{display:block;width:100%;height:auto}}
.live{{background:{ZEE};border-radius:10px;padding:14px 16px 6px;margin:14px 0;font:15px/1.5 {SANS}}}
.live .label{{color:#4f7f9e;font-size:11px;margin-bottom:6px}}
.live p{{margin:0 0 8px}}
.bron{{font:12px/1.5 {SANS};color:#888}}
.bron a{{color:#888}}
.aftel{{font:14px/1.5 {SANS};color:#555;margin-top:12px}}
h3{{font:600 13px/1.3 {SANS};letter-spacing:.12em;text-transform:uppercase;color:#888;margin:44px 0 10px}}
details{{background:#fff;border-radius:10px;margin:0 0 8px;padding:12px 18px}}
summary{{cursor:pointer;font:600 15px/1.4 {SANS}}}
summary span{{color:#999;font-weight:400}}
details p{{margin:10px 0 4px}}
footer{{max-width:720px;margin:0 auto;padding:0 22px 40px;font:13px/1.5 {SANS};color:#888}}
"""


def _editie_blok(e, live_regels, aftel, kop, kaart_pad):
    live = ""
    if live_regels:
        live = ('<div class="live"><div class="label">Deze week, live</div>'
                + "".join(f"<p>{escape(r)}</p>" for r in live_regels) + "</div>")
    return f"""<article class="kaart">
  <div class="in">
    <div class="label">{escape(kop)}</div>
    <h2>{escape(e['titel'])}</h2>
    <div class="waar">Waar ze nu ongeveer zitten: <b>{escape(e['regio_naam'])}</b></div>
  </div>
  <img src="{kaart_pad}" alt="Kaartje: {escape(e['regio_naam'])}">
  <div class="in">
    <p>{escape(e['tekst'])}</p>
    {live}
    <p><b>Weetje.</b> {escape(e['weetje'])}</p>
    <div class="bron">{_bronregel(e['bron'], '')}</div>
    <div class="aftel">{escape(aftel or '')}</div>
  </div>
</article>"""


def site_html(huidig, archief, welkom=None):
    """huidig: (e, live, aftel, kop) of None; archief: lijst (e, zondag, nummer), nieuwste eerst."""
    if welkom:
        e, live, aftel, kop = welkom
        hoofd = _editie_blok(e, live, aftel, kop, f"kaarten/{e['regio']}.png")
    else:
        e, live, aftel, kop = huidig
        hoofd = _editie_blok(e, live, aftel, kop, f"kaarten/{e['regio']}.png")
    oud = ""
    if archief:
        items = []
        for e2, zondag, nr in archief:
            items.append(
                f"<details><summary>#{nr} · {escape(e2['titel'])} "
                f"<span>· {mooie_datum(zondag)} {zondag.year} · {escape(e2['regio_naam'])}</span></summary>"
                f"<p>{escape(e2['tekst'])}</p><p><b>Weetje.</b> {escape(e2['weetje'])}</p>"
                f"<div class='bron'>{_bronregel(e2['bron'], '')}</div></details>")
        oud = "<h3>Eerdere edities</h3>" + "".join(items)
    return f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pete's Gierpost</title>
<meta name="description" content="Elke zondag: waar zitten de gierzwaluwen nu?">
<link rel="icon" href="data:image/svg+xml,{GIERZWALUW_SVG.replace('currentColor', '%23c0392b').replace('#', '%23').replace('"', "'")}">
<style>{SITE_CSS}</style></head>
<body>
<header class="kop">{GIERZWALUW_SVG}<div><h1>Pete's Gierpost</h1>
<p>Elke zondag om negen uur: waar zitten de gierzwaluwen nu?</p></div></header>
<main>{hoofd}{oud}</main>
<footer>Gemaakt door Koen, met Claude. Routes en datums zijn gemiddelden uit onderzoek met
lichtloggers (vooral Klaassen e.a. 2014); de echte vogels houden zich daar niet altijd aan.
Weer: Open-Meteo. Kaart: Natural Earth.</footer>
</body></html>"""
