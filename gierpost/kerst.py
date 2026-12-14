"""De kerstmail: één keer, op het moment dat Pete zijn cadeau openmaakt.
Geschreven namens zijn gierzwaluwen. Verstuur met Run workflow → kerst (eerst kerst-proef om hem
zelf te zien). Op of na 27 december komt nr. 1 een paar minuten na de kerstmail.
De tekst hieronder mag je vrij aanpassen; {dagen} wordt bij het versturen ingevuld met het aantal
dagen tot 8 mei, {eerste} met wanneer de eerste weekmail komt."""
from html import escape

from .opmaak import INKT, ROOD, SANS, SERIF, ZAND, _kopregel_mail

ONDERWERP = "Kerstpost van je gierzwaluwen"
KOP = "Pete's Gierpost · kerst 2026"
TITEL = "Kerstpost uit Mozambique"
AANHEF = "Beste Peter,"
ALINEAS = [
    "Zoals we vaak te horen krijgen, is de winter voor jou erg lang, omdat je ons dan zo moet "
    "missen. Daarom hebben we de hulp van de kerstman ingeschakeld om je elke week op de hoogte te "
    "houden van hoe we ons vermaken.",
    "Vanaf nu krijg je elke zondag om negen uur 's ochtends een mail. Daarin lees je hoe het met "
    "ons gaat en waar ter wereld we op dat moment zitten, met een kaartje erbij. Je ziet wat voor "
    "weer we die week kunnen verwachten, een mooie foto van de plek waar we zijn, een feitje over "
    "ons en onze omgeving en een tip voor thuis. En we tellen af hoeveel nachtjes je nog moet "
    "slapen voordat je ons weer ziet. {eerste}",
    "Zo houden we toch een beetje contact met je.",
    "We kijken ernaar uit om je over {dagen} dagen weer te zien. Voor nu: een hele fijne kerst "
    "vanuit Mozambique!",
]
GROET = ["Liefs,", "je gierzwaluwen"]
ONDERSCHRIFT = "Foto: door jou gemaakt. De muts en de trui kregen we van de kerstman."
ONDERSCHRIFT_DUO = "Twee van jouw foto's in één. De mutsen en sjaals kregen we ook van de kerstman."


def _alineas(dagen, eerste):
    return [a.format(dagen=dagen, eerste=eerste) for a in ALINEAS]


def kerst_html(kaart_src, foto_src, duo_src, logo_src, regio, dagen, eerste, kop=KOP):
    p = 'style="margin:0 0 14px"'
    brief = (f'<p {p}>{escape(AANHEF)}</p>'
             + "".join(f'<p {p}>{escape(a)}</p>' for a in _alineas(dagen, eerste))
             + f'<p style="margin:18px 0 4px">{"<br>".join(escape(g) for g in GROET)}</p>')
    onderschrift = lambda t: f'<div style="padding:5px 26px 0;font:12px/1.4 {SANS};color:#999">{escape(t)}</div>'
    beeld = lambda src, alt: (f'<img src="{src}" alt="{escape(alt)}" width="560" style="display:block;'
                              f'width:100%;max-width:560px;height:auto;border:0">')
    return f"""<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0;padding:0;background:{ZAND}">
<div style="background:{ZAND};padding:24px 10px">
<div style="max-width:560px;margin:0 auto;background:#ffffff;border-radius:12px;overflow:hidden;color:{INKT}">
  <div style="padding:22px 26px 10px">
    {_kopregel_mail(kop, logo_src)}
    <h1 style="font:700 30px/1.2 {SERIF};margin:12px 0 4px">{escape(TITEL)}</h1>
  </div>
  {beeld(foto_src, "Een gierzwaluw met een kerstmuts en een kersttrui")}
  {onderschrift(ONDERSCHRIFT)}
  <div style="padding:20px 26px 8px;font:17px/1.6 {SERIF}">{brief}</div>
  {beeld(duo_src, "Twee gierzwaluwen met kerstmutsen en sjaals")}
  {onderschrift(ONDERSCHRIFT_DUO)}
  <div style="padding:22px 26px 8px;font:600 11px/1 {SANS};letter-spacing:.1em;text-transform:uppercase;color:{ROOD}">Hier zitten we nu ongeveer</div>
  {beeld(kaart_src, "Kaartje: " + regio)}
  <div style="height:16px"></div>
</div></div></body></html>"""


def kerst_tekst(dagen, eerste, kop=KOP):
    delen = [kop, "", TITEL.upper(), "", AANHEF, ""] + [a + "\n" for a in _alineas(dagen, eerste)]
    delen += GROET
    return "\n".join(delen)
