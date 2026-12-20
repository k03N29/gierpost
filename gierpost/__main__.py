"""Pete's Gierpost.

    python3 -m gierpost --modus gepland     zondag vanaf 9:00: editie versturen (één keer per week)
    python3 -m gierpost --modus proef       nu een proefmail naar het eigen Gmail-adres
    python3 -m gierpost --modus nu          editie van de afgelopen zondag alsnog versturen
    python3 -m gierpost --modus site        alleen de site bijwerken
    python3 -m gierpost --modus voorbeeld   mail + site lokaal als HTML, zonder versturen

Omgevingsvariabelen (GitHub-secrets): GMAIL_ADDRESS, GMAIL_APP_PASSWORD, RECIPIENTS, SITE_URL.
"""
import argparse
import json
import os
import shutil
import smtplib
import sys
import time
import urllib.request
from datetime import date
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path

from . import weer
from .edities import EDITIES, EERSTE
from .kerst import ONDERWERP as KERST_ONDERWERP, KOP as KERST_KOP, kerst_html, kerst_tekst
from .kalender import (START, VERZENDUUR, aftellen, dagen_tot_terug, editie_week, laatste_zondag,
                       mooie_datum, nu, nummer)
from .opmaak import mail_html, mail_tekst, site_html
from .plekken import PLEKKEN
from .regios import IN_DE_BUURT, REGIOS
from .route import kaart_naam
from .tips import TIPS

HIER = Path(__file__).resolve().parent.parent
STAAT = HIER / "staat" / "verzonden.json"
KAARTEN = HIER / "kaarten"
LOGO = HIER / "beeld" / "logo.png"
KERST_FOTO = HIER / "beeld" / "kerst.jpg"
KERST_LOGO = HIER / "beeld" / "kerst_logo.png"
KERST_DUO = HIER / "beeld" / "kerst_duo.jpg"
# De eerste editie gaat mee met de kerstmail; de kerstmail eerst, dit aantal seconden later nr. 1.
PAUZE_NA_KERST = 90
EERSTE_MEE = "De eerste komt over een paar minuten al binnen."
EERSTE_LATER = "De eerste mail komt al op zondag 27 december."
# Wikimedia wil een eigen User-Agent; bewust zonder namen of adressen.
FOTO_UA = {"User-Agent": "weekly-newsletter-bot/1.0 (+https://www.mediawiki.org/wiki/API:Etiquette)"}


def editie_voor(zondag: date, week: int | None = None) -> dict:
    """week: forceer een editieweek (voor een proef van een andere week)."""
    wk = week or editie_week(zondag)
    e = dict(EDITIES[wk])
    if week is None and nummer(zondag) == 1:
        e.update(EERSTE)
    e["week"] = wk
    e["regio_naam"] = REGIOS[e["regio"]]["naam"]
    e["kaart"] = kaart_naam(wk)
    e["plek"] = PLEKKEN[wk]
    e["tip"] = TIPS[wk]
    return e


def live_voor(e: dict) -> list:
    if not e.get("live"):
        return []
    r = REGIOS[e["regio"]]
    w = weer.haal(r["lat"], r["lon"])
    regels = []
    for soort in e["live"]:
        if soort == "regen":
            plekken = [(naam, land, weer.haal(lat, lon, pogingen=1))
                       for naam, land, lat, lon in IN_DE_BUURT.get(e["regio"], [])]
            thuis = REGIOS["strijen"]
            regels.extend(weer.blok_regen(w, r["naam"], plekken,
                                          weer.haal(thuis["lat"], thuis["lon"], pogingen=1)))
        elif soort == "wind":
            koers, naam = e["koers"]
            regels.append(weer.blok_wind(w, r["naam"], koers, naam))
        elif soort == "strijen":
            regels.append(weer.blok_strijen(w))
        elif soort == "lokker":
            regels.append(weer.blok_lokker(w))
    return [x for x in regels if x]


def kop_voor(zondag: date, proef: bool) -> str:
    nr = nummer(zondag)
    deel = f"nr. {nr}" if nr >= 1 else "proefnummer"
    return f"{'[PROEF] ' if proef else ''}Pete's Gierpost · {deel} · zondag {mooie_datum(zondag)}"


def lees_staat() -> dict:
    return json.loads(STAAT.read_text()) if STAAT.exists() else {}


def schrijf_staat(staat: dict):
    STAAT.parent.mkdir(exist_ok=True)
    STAAT.write_text(json.dumps(staat, indent=2, sort_keys=True) + "\n")


def site_url() -> str:
    return os.environ.get("SITE_URL", "").strip().lower()


def haal_foto(url):
    """Foto ophalen om in de mail te zetten: een eigen uitsnede uit beeld/, of van Wikimedia.
    None als het niet lukt; dan linkt de mail gewoon naar de foto."""
    if not url.startswith("http"):
        pad = HIER / url
        return (pad.read_bytes(), "jpeg") if pad.exists() else None
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=FOTO_UA), timeout=30) as r:
            data = r.read()
            soort = r.headers.get_content_type()
        if soort.startswith("image/") and len(data) > 1000:
            return data, soort.split("/", 1)[1]
        print(f"Foto ophalen gaf {soort}; de mail linkt naar Wikimedia.")
    except Exception as fout:
        print(f"Foto ophalen lukte niet ({fout}); de mail linkt naar Wikimedia.")
    return None


def nieuw_bericht(onderwerp, ontvangers):
    msg = EmailMessage()
    msg["Subject"] = onderwerp
    msg["From"] = formataddr(("Pete's Gierpost", os.environ["GMAIL_ADDRESS"].strip()))
    msg["To"] = ", ".join(ontvangers)
    return msg


def verstuur_kerst(vandaag, ontvangers, proef, eerste_zin):
    e = editie_voor(laatste_zondag(vandaag))
    dagen = dagen_tot_terug(vandaag)
    kop = f"{'[PROEF] ' if proef else ''}{KERST_KOP}"
    msg = nieuw_bericht(f"{'[PROEF] ' if proef else ''}{KERST_ONDERWERP}", ontvangers)
    msg.set_content(kerst_tekst(dagen, eerste_zin, kop))
    msg.add_alternative(kerst_html("cid:kaart", "cid:kerstfoto", "cid:duo", "cid:logo", e["regio_naam"],
                                   dagen, eerste_zin, kop), subtype="html")
    html = msg.get_payload()[1]
    html.add_related(KERST_LOGO.read_bytes(), "image", "png", cid="<logo>", filename="logo.png")
    html.add_related(KERST_FOTO.read_bytes(), "image", "jpeg", cid="<kerstfoto>", filename="kerst.jpg")
    html.add_related(KERST_DUO.read_bytes(), "image", "jpeg", cid="<duo>", filename="kerst_duo.jpg")
    html.add_related((KAARTEN / e["kaart"]).read_bytes(), "image", "png", cid="<kaart>",
                     filename="kaart.png")
    verzend(msg, len(ontvangers))


def verstuur(e, live, zondag, ontvangers, proef):
    kop = kop_voor(zondag, proef)
    aftel = aftellen(zondag)
    msg = nieuw_bericht(f"{'[PROEF] ' if proef else ''}Pete's Gierpost: {e['titel']}", ontvangers)
    msg.set_content(mail_tekst(e, live, aftel, site_url(), kop))
    foto = haal_foto(e["plek"]["foto"])
    msg.add_alternative(mail_html(e, live, aftel, site_url(), "cid:kaart", kop,
                                  "cid:foto" if foto else None, "cid:logo"), subtype="html")
    png = (KAARTEN / e["kaart"]).read_bytes()
    msg.get_payload()[1].add_related(png, "image", "png", cid="<kaart>", filename="kaart.png")
    msg.get_payload()[1].add_related(LOGO.read_bytes(), "image", "png", cid="<logo>",
                                     filename="logo.png")
    if foto:
        data, sub = foto
        msg.get_payload()[1].add_related(data, "image", sub, cid="<foto>",
                                         filename="foto." + ("jpg" if sub == "jpeg" else sub))
    verzend(msg, len(ontvangers))


def verzend(msg, aantal):
    adres = os.environ["GMAIL_ADDRESS"].strip()
    wachtwoord = os.environ["GMAIL_APP_PASSWORD"].replace(" ", "").strip()
    laatste_fout = None
    for poging in range(3):
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=60) as s:
                s.login(adres, wachtwoord)
                s.send_message(msg)
            print(f"Verstuurd naar {aantal} adres(sen): {msg['Subject']}")
            return
        except smtplib.SMTPAuthenticationError:
            raise SystemExit(
                "Gmail weigert het app-wachtwoord. Waarschijnlijk is je Google-wachtwoord "
                "veranderd. Maak een nieuw app-wachtwoord en zet het in het secret "
                "GMAIL_APP_PASSWORD.")
        except Exception as fout:  # netwerk: even wachten en opnieuw
            laatste_fout = fout
            time.sleep(20 * (poging + 1))
    raise SystemExit(f"Versturen mislukt na 3 pogingen: {laatste_fout}")


def bouw_site(vandaag: date, live_cache=None):
    uit = HIER / "_site"
    if uit.exists():
        shutil.rmtree(uit)
    (uit / "kaarten").mkdir(parents=True)
    for png in KAARTEN.glob("*.png"):
        shutil.copy(png, uit / "kaarten" / png.name)
    shutil.copy(LOGO, uit / "logo.png")
    shutil.copytree(HIER / "beeld" / "plekken", uit / "beeld" / "plekken")
    zondag = laatste_zondag(vandaag)
    if zondag < START:
        e = editie_voor(START)
        e = dict(e, titel="Welkom bij Pete's Gierpost",
                 tekst=("De eerste editie komt op zondag 27 december om negen uur in je mail. "
                        "Daarna elke zondag: waar je gierzwaluwen nu ongeveer zitten, wat ze "
                        "daar doen en welk weer ze er hebben. Nu, met kerst, zitten ze zo ver "
                        "van Strijen als ze het hele jaar komen: rond Malawi en Mozambique."))
        live = live_cache if live_cache is not None else live_voor(e)
        welkom = (e, live, aftellen(vandaag), "Pete's Gierpost · vanaf 27 december")
        html = site_html(None, [], welkom=welkom)
    else:
        e = editie_voor(zondag)
        live = live_cache if live_cache is not None else live_voor(e)
        huidig = (e, live, aftellen(zondag), kop_voor(zondag, False))
        archief = []
        z = zondag
        while True:
            z = date.fromordinal(z.toordinal() - 7)
            if z < START:
                break
            archief.append((editie_voor(z), z, nummer(z)))
        html = site_html(huidig, archief)
    (uit / "index.html").write_text(html, encoding="utf-8")
    (uit / ".nojekyll").write_text("")
    print(f"Site gebouwd in {uit}")


def kerst_modus(modus, vandaag, moment, staat):
    eerste_sleutel = START.isoformat()
    if modus == "kerst-proef":
        # precies wat Pete krijgt: de kerstmail en daarna nr. 1, maar alleen naar het eigen adres
        mij = [os.environ["GMAIL_ADDRESS"].strip()]
        verstuur_kerst(vandaag, mij, proef=True, eerste_zin=EERSTE_MEE)
        time.sleep(PAUZE_NA_KERST)
        e1 = editie_voor(START)
        verstuur(e1, live_voor(e1), START, mij, proef=True)
        return
    if "kerst" in staat:
        print(f"De kerstmail is al verstuurd ({staat['kerst']}); niks gedaan.")
        return
    ontvangers = [a.strip() for a in os.environ["RECIPIENTS"].split(",") if a.strip()]
    if not ontvangers:
        raise SystemExit("RECIPIENTS is leeg: niemand om naar te mailen.")
    eerste_mee = vandaag >= START and eerste_sleutel not in staat
    verstuur_kerst(vandaag, ontvangers, proef=False,
                   eerste_zin=EERSTE_MEE if eerste_mee else EERSTE_LATER)
    staat["kerst"] = moment.isoformat(timespec="seconds")
    schrijf_staat(staat)
    if eerste_mee:
        time.sleep(PAUZE_NA_KERST)
        e1 = editie_voor(START)
        verstuur(e1, live_voor(e1), START, ontvangers, proef=False)
        staat[eerste_sleutel] = nu().isoformat(timespec="seconds") + " (met de kerstmail)"
        schrijf_staat(staat)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--modus", required=True,
                   choices=["gepland", "proef", "nu", "site", "voorbeeld", "kerst", "kerst-proef"])
    p.add_argument("--datum", help="doe alsof het vandaag deze datum is (JJJJ-MM-DD), voor testen")
    p.add_argument("--week", type=int, choices=range(1, 54), metavar="1-53",
                   help="alleen bij proef/voorbeeld: laat de editie van deze week zien")
    args = p.parse_args()

    moment = nu()
    vandaag = date.fromisoformat(args.datum) if args.datum else moment.date()
    zondag = laatste_zondag(vandaag)
    week = args.week if args.modus in ("proef", "voorbeeld") else None
    e = editie_voor(zondag, week)
    staat = lees_staat()
    sleutel = zondag.isoformat()

    if args.modus == "voorbeeld":
        live = live_voor(e)
        uit = HIER / "_voorbeeld"
        uit.mkdir(exist_ok=True)
        kop = kop_voor(zondag, False)
        (uit / "mail.html").write_text(
            mail_html(e, live, aftellen(zondag), site_url() or "https://voorbeeld.github.io/gierpost/",
                      f"../kaarten/{e['kaart']}", kop,
                      None if e["plek"]["foto"].startswith("http") else "../" + e["plek"]["foto"],
                      logo_src="../beeld/logo.png"),
            encoding="utf-8")
        (uit / "kerst.html").write_text(
            kerst_html(f"../kaarten/{e['kaart']}", "../beeld/kerst.jpg", "../beeld/kerst_duo.jpg",
                       "../beeld/kerst_logo.png", e["regio_naam"], dagen_tot_terug(vandaag),
                       EERSTE_MEE), encoding="utf-8")
        (uit / "mail.txt").write_text(mail_tekst(e, live, aftellen(zondag), site_url(), kop),
                                      encoding="utf-8")
        bouw_site(vandaag, live_cache=live)
        print(f"Voorbeeld voor zondag {sleutel} (week {e['week']}) in {uit}")
        return

    if args.modus in ("kerst-proef", "kerst"):
        kerst_modus(args.modus, vandaag, moment, staat)
        bouw_site(vandaag)
        return

    live = live_voor(e)

    if args.modus == "gepland":
        # Maandag telt als inhaaldag: GitHub start geplande runs soms uren te laat, tot na middernacht.
        if vandaag.weekday() not in (6, 0):
            print("Geen zondag of maandag, niks te doen.")
        elif vandaag.weekday() == 6 and moment.hour < VERZENDUUR and not args.datum:
            print(f"Nog geen {VERZENDUUR}:00 in Nederland, deze run slaat over.")
        elif sleutel in staat:
            print(f"Editie van {sleutel} is al verstuurd.")
        elif zondag == START and "kerst" not in staat:
            print("Nr. 1 gaat mee met de kerstmail (Run workflow, modus kerst-ECHT). Nu niks verstuurd.")
        elif zondag < START:
            verstuur(e, live, zondag, [os.environ["GMAIL_ADDRESS"].strip()], proef=True)
            staat[sleutel] = moment.isoformat(timespec="seconds") + " (proef)"
            schrijf_staat(staat)
        else:
            ontvangers = [a.strip() for a in os.environ["RECIPIENTS"].split(",") if a.strip()]
            if not ontvangers:
                raise SystemExit("RECIPIENTS is leeg: niemand om naar te mailen.")
            verstuur(e, live, zondag, ontvangers, proef=False)
            staat[sleutel] = moment.isoformat(timespec="seconds")
            schrijf_staat(staat)
    elif args.modus == "proef":
        verstuur(e, live, zondag, [os.environ["GMAIL_ADDRESS"].strip()], proef=True)
    elif args.modus == "nu":
        if zondag < START:
            raise SystemExit("De krant is nog niet begonnen; gebruik 'proef'.")
        if sleutel in staat and "proef" not in staat[sleutel]:
            print(f"Editie van {sleutel} is al verstuurd; niks gedaan.")
        else:
            ontvangers = [a.strip() for a in os.environ["RECIPIENTS"].split(",") if a.strip()]
            verstuur(e, live, zondag, ontvangers, proef=False)
            staat[sleutel] = moment.isoformat(timespec="seconds") + " (handmatig)"
            schrijf_staat(staat)

    bouw_site(vandaag, live_cache=live)


if __name__ == "__main__":
    sys.exit(main())
