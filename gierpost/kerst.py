"""De kerstmail: één keer, op het moment dat Pete zijn cadeau openmaakt.
Verstuur met Run workflow → kerst (eerst kerst-proef om hem zelf te zien).
De tekst hieronder mag je vrij aanpassen."""
from html import escape

from .opmaak import INKT, ROOD, SANS, SERIF, ZAND, _kopregel_mail

ONDERWERP = "Fijne kerst, pap!"
KOP = "Pete's Gierpost · kerst 2026"
TITEL = "Fijne kerst, pap!"
ALINEAS = [
    "Hierbij jouw eigen wekelijkse gierzwaluw-mailservice.",
    "Vanaf nu krijg je elke zondag om negen uur een mail: waar jouw gierzwaluwen op dat "
    "moment ongeveer zitten, wat ze daar doen en wat voor weer ze er hebben. Met een kaartje, "
    "een foto van een gierzwaluw op die plek (of van de plek zelf), een flink weetje uit het "
    "onderzoek en een tip voor thuis.",
    "De eerste komt zondag 27 december. Nu, met kerst, zitten ze rond Malawi en Mozambique: "
    "zo ver van Strijen als ze het hele jaar komen.",
]
GROET = "Liefs, Koen"
ONDERSCHRIFT = "Foto: jijzelf. De kerstmuts heb ik erop gezet."


def kerst_html(kaart_src, foto_src, logo_src, regio, aftel, site_url, kop=KOP):
    alineas = "".join(f'<p style="margin:0 0 14px">{escape(a)}</p>' for a in ALINEAS)
    site = (f'<p style="margin:0 0 14px">Alle edities staan ook op '
            f'<a href="{escape(site_url)}" style="color:{ROOD}">{escape(site_url)}</a>.</p>'
            if site_url else "")
    return f"""<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;padding:0;background:{ZAND}">
<div style="background:{ZAND};padding:24px 10px">
<div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:12px;overflow:hidden;color:{INKT}">
  <div style="padding:22px 26px 10px">
    {_kopregel_mail(kop, logo_src)}
    <h1 style="font:700 30px/1.2 {SERIF};margin:12px 0 4px">{escape(TITEL)}</h1>
  </div>
  <img src="{foto_src}" alt="Een gierzwaluw met een kerstmuts" width="560" style="display:block;width:100%;max-width:560px;height:auto;border:0">
  <div style="padding:5px 26px 0;font:12px/1.4 {SANS};color:#999">{escape(ONDERSCHRIFT)}</div>
  <div style="padding:20px 26px 4px;font:17px/1.6 {SERIF}">{alineas}{site}
    <p style="margin:0 0 6px">{escape(GROET)}</p>
  </div>
  <div style="padding:14px 26px 8px;font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;color:{ROOD}">Waar ze nu ongeveer zitten</div>
  <img src="{kaart_src}" alt="Kaartje: {escape(regio)}" width="560" style="display:block;width:100%;max-width:560px;height:auto;border:0">
  <div style="padding:14px 26px 20px;font:14px/1.5 {SANS};color:#555">{escape(aftel)}</div>
</div></div></body></html>"""


def kerst_tekst(aftel, site_url, kop=KOP):
    delen = [kop, "", TITEL.upper(), ""] + [a + "\n" for a in ALINEAS]
    if site_url:
        delen.append(f"Alle edities staan ook op {site_url}\n")
    delen += [GROET, "", aftel]
    return "\n".join(delen)
