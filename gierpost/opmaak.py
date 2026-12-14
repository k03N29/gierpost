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

def _bronregel(sleutels, link_stijl):
    if not sleutels:
        return ""
    delen = []
    for s in sleutels:
        naam, url = BRONNEN[s]
        delen.append(f'<a href="{escape(url)}" style="{link_stijl}">{escape(naam)}</a>')
    return "Bron: " + "; ".join(delen)


def _alineas(tekst, p_stijl=""):
    """Tekst met lege regels ertussen wordt losse <p>'s."""
    stijl = f' style="{p_stijl}"' if p_stijl else ""
    return "".join(f"<p{stijl}>{escape(a.strip())}</p>" for a in tekst.split("\n\n") if a.strip())


def _licentie(p):
    return "publiek domein" if p["licentie"].lower() == "public domain" else p["licentie"]


def _fotocredit(p, link_stijl):
    uitsnede = " (uitsnede)" if p.get("uitsnede") else ""
    return (f'Foto: <a href="{escape(p["pagina"])}" style="{link_stijl}">{escape(p["maker"])}</a>, '
            f'{escape(_licentie(p))}, via {escape(p.get("bron", "Wikimedia Commons"))}{uitsnede}')


def _plek_mail(e, foto_src):
    p = e.get("plek")
    if not p:
        return ""
    src = foto_src or p["foto"]
    return (f'<div style="padding:18px 26px 8px;font:600 11px/1 {SANS};letter-spacing:.1em;'
            f'text-transform:uppercase;color:{ROOD}">Zo ziet het eruit</div>'
            f'<img src="{escape(src)}" alt="{escape(p["onderschrift"])}" width="560" '
            f'style="display:block;width:100%;max-width:560px;height:auto;border:0">'
            f'<div style="padding:5px 26px 0;font:11px/1.4 {SANS};color:#999">'
            f'{_fotocredit(p, "color:#999")}</div>'
            f'<div style="padding:8px 26px 6px;font:16px/1.55 {SERIF}"><i>{escape(p["onderschrift"])}</i> '
            f'{escape(p["weetje"])} <a href="{escape(p["link"])}" style="color:{ROOD}">Lees meer</a></div>')


def _tip_mail(e):
    if not e.get("tip"):
        return ""
    tekst, link = e["tip"]
    return (f'<div style="margin:12px 26px 8px;padding:12px 16px;background:{ZAND};'
            f'border-left:3px solid {ROOD};border-radius:4px;font:15px/1.5 {SANS};color:{INKT}">'
            f'<div style="font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;'
            f'color:{ROOD};margin-bottom:7px">Tip van de week</div>{escape(tekst)} '
            f'<a href="{escape(link)}" style="color:{ROOD}">Meer info</a></div>')


def _kopregel_mail(kop, logo_src):
    regel = (f'<div style="font:600 12px/1.3 {SANS};letter-spacing:.12em;text-transform:uppercase;'
             f'color:{ROOD}">{escape(kop)}</div>')
    if not logo_src:
        return regel
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td style="padding:0 12px 0 0;vertical-align:middle"><img src="{escape(logo_src)}" '
            f'width="48" height="48" alt="" style="display:block;width:48px;height:48px;'
            f'border:0;border-radius:50%"></td>'
            f'<td style="vertical-align:middle">{regel}</td></tr></table>')


def mail_html(e, live_regels, aftel, site_url, kaart_src, kop, foto_src=None, logo_src=None):
    link = f"color:{ROOD};text-decoration:underline"
    live = ""
    if live_regels:
        regels = "".join(f'<p style="margin:0 0 8px">{escape(r)}</p>' for r in live_regels)
        live = (f'<div style="margin:16px 26px 6px;padding:14px 16px 6px;background:{ZEE};'
                f'border-radius:8px;font:14px/1.5 {SANS};color:{INKT}">'
                f'<div style="font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;'
                f'color:#4f7f9e;margin-bottom:8px">Deze week, live</div>{regels}</div>')
    archief = (f' Alle edities: <a href="{escape(site_url)}" style="{link}">{escape(site_url)}</a>'
               if site_url else "")
    return f"""<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;padding:0;background:{ZAND}">
<div style="background:{ZAND};padding:24px 10px">
<div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:12px;overflow:hidden;color:{INKT}">
  <div style="padding:22px 26px 10px">
    {_kopregel_mail(kop, logo_src)}
    <h1 style="font:700 26px/1.2 {SERIF};margin:8px 0 6px">{escape(e['titel'])}</h1>
    <div style="font:14px/1.4 {SANS};color:#666">Waar ze nu ongeveer zitten: <b style="color:{INKT}">{escape(e['regio_naam'])}</b></div>
  </div>
  <img src="{kaart_src}" alt="Kaartje: {escape(e['regio_naam'])}" width="560" style="display:block;width:100%;max-width:560px;height:auto;border:0">
  {live}
  <div style="padding:14px 26px 0;font:17px/1.6 {SERIF}">{_alineas(e['tekst'], 'margin:0 0 12px')}</div>
  <div style="padding:6px 26px 0;font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;color:{ROOD}">Weetje</div>
  <div style="padding:8px 26px 2px;font:16px/1.55 {SERIF}">{_alineas(e['weetje'], 'margin:0 0 10px')}</div>
  <div style="padding:2px 26px 4px;font:12px/1.5 {SANS};color:#888">{_bronregel(e['bron'], 'color:#888')}</div>
  {_plek_mail(e, foto_src)}
  {_tip_mail(e)}
  <div style="padding:10px 26px 20px;font:14px/1.5 {SANS};color:#555">{escape(aftel)}</div>
  <div style="padding:14px 26px 18px;border-top:1px solid #eee;font:12px/1.5 {SANS};color:#999">
    Deze mail is automatisch geschreven en verstuurd door Pete's Gierpost, gemaakt door Koen met Claude.
    De route is een gemiddelde uit onderzoek met loggers, het weer is echt. Logo: foto van Pete zelf. Overige foto's: Wikimedia Commons en iNaturalist, makers staan erbij.{archief}
  </div>
</div></div></body></html>"""


def mail_tekst(e, live_regels, aftel, site_url, kop):
    delen = [kop, "", e["titel"].upper(), f"Waar ze nu ongeveer zitten: {e['regio_naam']}", ""]
    if live_regels:
        delen += ["DEZE WEEK, LIVE"] + live_regels + [""]
    delen += [e["tekst"], "", "WEETJE", e["weetje"]]
    for s in e["bron"]:
        naam, url = BRONNEN[s]
        delen.append(f"Bron: {naam} ({url})")
    p = e.get("plek")
    if p:
        delen += ["", "ZO ZIET HET ERUIT", f"{p['onderschrift']} {p['weetje']}", f"Lees meer: {p['link']}",
                  f"Foto: {p['maker']}, {_licentie(p)}, via {p.get('bron', 'Wikimedia Commons')} ({p['pagina']})"]
    if e.get("tip"):
        tekst, link = e["tip"]
        delen += ["", "TIP VAN DE WEEK", tekst, f"Meer info: {link}"]
    delen += ["", aftel, "", "Automatisch geschreven en verstuurd door Pete's Gierpost, "
              "gemaakt door Koen met Claude."]
    if site_url:
        delen.append(f"Alle edities: {site_url}")
    return "\n".join(delen)


SITE_CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;background:{ZAND};color:{INKT};font:17px/1.6 {SERIF}}}
.kop{{max-width:720px;margin:0 auto;padding:40px 22px 10px;display:flex;align-items:center;gap:14px}}
.kop .logo{{width:68px;height:68px;border-radius:50%;flex:none;display:block}}
.kop h1{{font:700 34px/1.1 {SERIF};margin:0}}
.kop p{{margin:4px 0 0;font:15px/1.4 {SANS};color:#6b6b6b}}
main{{max-width:720px;margin:0 auto;padding:10px 22px 60px}}
.kaart{{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.06)}}
.kaart .in{{padding:22px 26px}}
.label{{font:600 12px/1.3 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{ROOD}}}
.kaart h2{{font:700 28px/1.2 {SERIF};margin:8px 0 6px}}
.waar{{font:14px/1.4 {SANS};color:#666}}
.kaart img{{display:block;width:100%;height:auto}}
.live{{background:{ZEE};border-radius:10px;padding:14px 16px 6px;margin:0 0 14px;font:15px/1.5 {SANS}}}
.weetjekop{{font-size:11px;margin-top:18px}}
.live .label{{color:#4f7f9e;font-size:11px;margin-bottom:6px}}
.live p{{margin:0 0 8px}}
.bron{{font:12px/1.5 {SANS};color:#888}}
.bron a{{color:#888}}
.aftel{{font:14px/1.5 {SANS};color:#555;margin-top:12px}}
.in.plekkop{{padding-bottom:8px;padding-top:6px}}
.credit{{font:11px/1.4 {SANS};color:#999;margin-bottom:8px}}
.credit a{{color:#999}}
.in.na{{padding-top:4px}}
.in.na p:first-of-type{{margin-top:6px}}
.tip{{background:{ZAND};border-left:3px solid {ROOD};border-radius:4px;padding:12px 16px;font:15px/1.5 {SANS}}}
.tip .label{{font-size:11px;margin-bottom:6px}}
a{{color:{ROOD}}}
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
    {live}
    {_alineas(e['tekst'])}
    <div class="label weetjekop">Weetje</div>
    {_alineas(e['weetje'])}
    <div class="bron">{_bronregel(e['bron'], '')}</div>
  </div>
  {_plek_site(e)}
  <div class="in na">
    {_tip_site(e)}
    <div class="aftel">{escape(aftel or '')}</div>
  </div>
</article>"""


def _plek_site(e):
    p = e.get("plek")
    if not p:
        return ""
    return (f'<div class="in plekkop"><div class="label">Zo ziet het eruit</div></div>'
            f'<img src="{escape(p["foto"])}" alt="{escape(p["onderschrift"])}" loading="lazy">'
            f'<div class="in na"><div class="credit">{_fotocredit(p, "")}</div>'
            f'<p><i>{escape(p["onderschrift"])}</i> {escape(p["weetje"])} '
            f'<a href="{escape(p["link"])}">Lees meer</a></p></div>')


def _tip_site(e):
    if not e.get("tip"):
        return ""
    tekst, link = e["tip"]
    return (f'<div class="tip"><div class="label">Tip van de week</div>{escape(tekst)} '
            f'<a href="{escape(link)}">Meer info</a></div>')


def site_html(huidig, archief, welkom=None):
    """huidig: (e, live, aftel, kop) of None; archief: lijst (e, zondag, nummer), nieuwste eerst."""
    if welkom:
        e, live, aftel, kop = welkom
        hoofd = _editie_blok(e, live, aftel, kop, f"kaarten/{e['kaart']}")
    else:
        e, live, aftel, kop = huidig
        hoofd = _editie_blok(e, live, aftel, kop, f"kaarten/{e['kaart']}")
    oud = ""
    if archief:
        items = []
        for e2, zondag, nr in archief:
            items.append(
                f"<details><summary>#{nr} · {escape(e2['titel'])} "
                f"<span>· {mooie_datum(zondag)} {zondag.year} · {escape(e2['regio_naam'])}</span></summary>"
                f"{_alineas(e2['tekst'])}<p><b>Weetje.</b></p>{_alineas(e2['weetje'])}"
                f"<p><b>De plek.</b> {escape(e2['plek']['onderschrift'])} {escape(e2['plek']['weetje'])}</p>"
                f"<p><b>Tip.</b> {escape(e2['tip'][0])}</p>"
                f"<div class='bron'>{_bronregel(e2['bron'], '')}</div></details>")
        oud = "<h3>Eerdere edities</h3>" + "".join(items)
    return f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pete's Gierpost</title>
<meta name="description" content="Elke zondag: waar zitten de gierzwaluwen nu?">
<link rel="icon" type="image/png" href="logo.png">
<link rel="apple-touch-icon" href="logo.png">
<style>{SITE_CSS}</style></head>
<body>
<header class="kop"><img class="logo" src="logo.png" alt="" width="68" height="68"><div><h1>Pete's Gierpost</h1>
<p>Elke zondag om negen uur: waar zitten de gierzwaluwen nu?</p></div></header>
<main>{hoofd}{oud}</main>
<footer>Gemaakt door Koen, met Claude. Routes en datums zijn gemiddelden uit onderzoek met
lichtloggers (vooral Klaassen e.a. 2014); de echte vogels houden zich daar niet altijd aan.
Weer: Open-Meteo. Kaart: Natural Earth. Logo: foto van Pete zelf. Overige foto's: Wikimedia
Commons en iNaturalist, makers staan bij elke foto.</footer>
</body></html>"""
