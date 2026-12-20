"""Droge test: alle weken renderen, verzendlogica met nep-SMTP, geen netwerk nodig.

    python3 tests/test_gierpost.py
"""
import os
import shutil
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import gierpost.__main__ as gp  # noqa: E402
from gierpost import weer, kalender  # noqa: E402
from gierpost.edities import EDITIES  # noqa: E402
from gierpost.bronnen import BRONNEN  # noqa: E402
from gierpost.regios import REGIOS  # noqa: E402
from gierpost.route import WEKEN, kaart_naam, positie  # noqa: E402
from gierpost.plekken import PLEKKEN  # noqa: E402
from gierpost.tips import TIPS  # noqa: E402

NEPWEER = {
    "regen_vorige": 31.2, "regen_komend": 12.0,
    "tmax": [13, 12, 14, 18, 20, 21, 19], "regen_dagen": [4, 6, 1, 0, 0, 2, 0],
    "wind_snelheid": [22, 30, 18], "wind_richting": [190, 200, 170],
    "zonsondergang": "21:58", "zon": [5.5, 6, 4, 7, 8, 6, 5], "onweer": 2,
}

fouten = []


def check(voorwaarde, melding):
    if not voorwaarde:
        fouten.append(melding)


# 1. Elke editie verwijst naar een bestaande regio, bron en kaart
check(sorted(WEKEN) == sorted(EDITIES), "route.py en edities.py hebben niet dezelfde weken")
for wk, e in EDITIES.items():
    check(e["regio"] in REGIOS, f"week {wk}: onbekende regio {e['regio']}")
    check((gp.KAARTEN / kaart_naam(wk)).exists(), f"week {wk}: kaart ontbreekt")
    p = positie(wk)
    check(-22 < p["lat"] < 58 and -22 < p["lon"] < 44, f"week {wk}: stip buiten de kaart")
    for b in e["bron"]:
        check(b in BRONNEN, f"week {wk}: onbekende bron {b}")
    if "wind" in e["live"]:
        check("koers" in e, f"week {wk}: wind zonder koers")
    check(len(e["tekst"]) < 1500 and len(e["weetje"]) < 2500, f"week {wk}: te lang")

# 1b. Foto, plekweetje en tip voor elke week; alleen vrije licenties
check(sorted(PLEKKEN) == sorted(EDITIES), "plekken.py en edities.py hebben niet dezelfde weken")
check(sorted(TIPS) == sorted(EDITIES), "tips.py en edities.py hebben niet dezelfde weken")
HIER = Path(__file__).resolve().parent.parent
for wk, p in PLEKKEN.items():
    lic = p["licentie"]
    if p.get("bron") == "iNaturalist":
        # eigen uitsnede van een iNaturalist-waarneming; niet-commercieel mag, 'geen bewerkingen' niet
        check(lic in ("CC0", "CC BY", "CC BY-SA", "CC BY-NC", "CC BY-NC-SA"), f"week {wk}: licentie {lic}")
        check((HIER / p["foto"]).is_file(), f"week {wk}: uitsnede ontbreekt")
        check(p["pagina"].startswith("https://www.inaturalist.org/observations/"), f"week {wk}: pagina")
    else:
        check(lic in ("CC0", "Public domain") or lic.startswith(("CC BY ", "CC BY-SA ")),
              f"week {wk}: licentie {lic}")
        check(p["foto"].startswith("https://") and "wikimedia.org/" in p["foto"], f"week {wk}: foto-url")
        check(p["pagina"].startswith("https://commons.wikimedia.org/wiki/File:"), f"week {wk}: pagina")
    check(p["link"].startswith("https://"), f"week {wk}: link")
    check(0 < len(p["maker"]) < 40, f"week {wk}: maker")
    check(len(p["onderschrift"]) < 220 and len(p["weetje"]) < 400, f"week {wk}: plektekst te lang")
for wk, (tekst, link) in TIPS.items():
    check(len(tekst) < 300 and link.startswith("https://"), f"week {wk}: tip")

# 2. Alle weken renderen met én zonder weer
with mock.patch.object(weer, "haal", return_value=None):
    for wk in EDITIES:
        e = gp.editie_voor(date(2027, 1, 3) + timedelta(weeks=wk))
        gp.mail_html(e, gp.live_voor(e), "x", "https://x", "cid:kaart", "kop")
with mock.patch.object(weer, "haal", return_value=NEPWEER):
    z = date(2026, 12, 27)
    for i in range(60):
        e = gp.editie_voor(z)
        live = gp.live_voor(e)
        check(all(live), f"{z}: leeg live-blok")
        z += timedelta(weeks=1)

# 3. Datums
check(kalender.laatste_zondag(date(2026, 12, 9)) == date(2026, 12, 6), "laatste zondag")
check(kalender.laatste_zondag(date(2026, 12, 27)) == date(2026, 12, 27), "zondag zelf")
check("eerste ei (19 mei)" in kalender.aftellen(date(2027, 5, 9)), "aftellen: eerste ei")
check("Over ongeveer 18 dagen komt" in kalender.aftellen(date(2027, 5, 23)), "aftellen: eerste jong")
check("laatste jongen" in kalender.aftellen(date(2027, 6, 13)), "aftellen: uitvliegen")
check("Morgen" in kalender.aftellen(date(2027, 7, 21)), "aftellen: morgen")
check("tot ze gemiddeld boven Strijen" in kalender.aftellen(date(2027, 1, 3)), "aftellen: winter")
check(kalender.nummer(date(2026, 12, 27)) == 1, "nummer 1")
check(kalender.nummer(date(2027, 1, 3)) == 2, "nummer 2")
check(kalender.iso_week(date(2027, 1, 3)) == 53, "week 53 bestaat in 2026")
check(gp.editie_voor(date(2026, 12, 27))["titel"].startswith("Welkom bij Pete's Gierpost"), "eerste editie")
check(gp.editie_voor(date(2027, 12, 26))["titel"].startswith("Kerst in de regentijd"), "jaar later")
# de zondagmail gaat over de week erna: welkom thuis op de zondag na 8 mei, eieren eind mei
T = lambda wk: EDITIES[wk]["titel"]  # noqa: E731
check(kalender.editie_week(date(2027, 5, 9)) == 19 and gp.editie_voor(date(2027, 5, 9))["titel"] == T(19),
      "welkom thuis valt niet op 9 mei")
check(kalender.editie_week(date(2027, 5, 23)) == 21 and "ei" in EDITIES[21]["titel"].lower(), "eieren niet eind mei")
check(kalender.editie_week(date(2027, 6, 13)) == 24 and "jong" in EDITIES[24]["tekst"].lower(), "jongen niet half juni")
check(gp.editie_voor(date(2027, 1, 10), week=30)["titel"] == T(30), "proef van een andere week")
check(gp.editie_voor(date(2026, 12, 27), week=53)["titel"] == T(53), "geforceerde week negeert welkom")

# 4. Verzendlogica met nep-SMTP en nepklok
verstuurd = []
berichten = []
NEPFOTO = (b"\xff\xd8\xff" + b"0" * 2000, "jpeg")


class NepSMTP:
    def __init__(self, *a, **k): pass
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def login(self, a, w): pass

    def send_message(self, m):
        verstuurd.append((m["To"], m["Subject"]))
        berichten.append(m)


def draai(modus, wanneer: datetime, env, foto=NEPFOTO):
    with mock.patch.object(gp, "nu", return_value=wanneer.replace(tzinfo=kalender.TZ)), \
         mock.patch.object(gp.smtplib, "SMTP_SSL", NepSMTP), \
         mock.patch.object(weer, "haal", return_value=NEPWEER), \
         mock.patch.object(gp, "haal_foto", return_value=foto), \
         mock.patch.dict(os.environ, env, clear=False), \
         mock.patch.object(sys, "argv", ["gierpost", "--modus", modus]):
        gp.main()


env = {"GMAIL_ADDRESS": "koen@example.com", "GMAIL_APP_PASSWORD": "abcd efgh ijkl mnop",
       "RECIPIENTS": "koen@example.com, pete@example.com", "SITE_URL": "https://koen.github.io/gierpost/"}

gp.PAUZE_NA_KERST = 0
with tempfile.TemporaryDirectory() as tmp:
    gp.STAAT = Path(tmp) / "verzonden.json"
    # zondag 13 dec, 8:00 -> niks; 9:05 -> proef naar Koen alleen; 11:00 -> niet nog eens
    draai("gepland", datetime(2026, 12, 13, 8, 0), env)
    check(len(verstuurd) == 0, "voor negen uur verstuurd")
    draai("gepland", datetime(2026, 12, 13, 9, 5), env)
    check(verstuurd == [("koen@example.com", f"[PROEF] Pete's Gierpost: {T(51)}")],
          f"proef 13 dec: {verstuurd}")
    draai("gepland", datetime(2026, 12, 13, 11, 0), env)
    check(len(verstuurd) == 1, "dubbel verstuurd")
    # maandag: niks
    draai("gepland", datetime(2026, 12, 14, 9, 0), env)
    check(len(verstuurd) == 1, "maandag verstuurd")
    # 27 dec (derde kerstdag): 's ochtends niks, want nr. 1 gaat mee met de kerstmail
    draai("gepland", datetime(2026, 12, 27, 9, 1), env)
    check(len(verstuurd) == 1, "nr. 1 ging al voor de kerstmail de deur uit")
    draai("kerst", datetime(2026, 12, 27, 15, 0), env)
    beide = "koen@example.com, pete@example.com"
    check(verstuurd[-2] == (beide, "Kerstpost van je gierzwaluwen") and verstuurd[-1][0] == beide
          and verstuurd[-1][1].startswith("Pete's Gierpost: Welkom bij Pete's Gierpost"), f"kerst + nr. 1: {verstuurd[-2:]}")
    html = berichten[-2].get_body(("html",)).get_content()
    cids = [d.get("Content-ID") for d in berichten[-2].walk()]
    check(all(c in html for c in ("cid:kerstfoto", "cid:duo", "cid:logo", "cid:kaart"))
          and all(c in cids for c in ("<kerstfoto>", "<duo>", "<logo>", "<kaart>")), "kerstmail mist plaatjes")
    check("over een paar minuten" in html and "Beste Peter" in html and "je gierzwaluwen" in html
          and "over 132 dagen" in html and "negen uur" in html and "github.io" not in html, "kerstmail-tekst")
    draai("gepland", datetime(2026, 12, 27, 16, 0), env)
    draai("kerst", datetime(2026, 12, 27, 16, 5), env)
    check(len(verstuurd) == 3, "kerstmail of nr. 1 dubbel verstuurd")
    # 'nu' op dinsdag na een gemiste zondag
    draai("nu", datetime(2027, 1, 5, 20, 0), env)
    check(len(verstuurd) == 4 and T(1) in verstuurd[-1][1], f"nu: {verstuurd[-1]}")
    draai("nu", datetime(2027, 1, 6, 20, 0), env)
    check(len(verstuurd) == 4, "nu dubbel")
    # proef mag altijd
    draai("proef", datetime(2027, 1, 6, 20, 0), env)
    check(verstuurd[-1][0] == "koen@example.com", "proef-ontvanger")
    # foto zit in de mail (cid:foto), en tip en naamsvermelding staan erin
    html = berichten[-1].get_body(("html",)).get_content()
    cids = [d.get("Content-ID") for d in berichten[-1].walk()]
    check("cid:foto" in html and "<foto>" in cids and "<kaart>" in cids, "foto niet ingesloten")
    check("cid:logo" in html and "<logo>" in cids, "logo niet ingesloten")
    check("Tip van de week" in html and "Wikimedia Commons" in html, "tip of fotocredit ontbreekt")
    tekst = berichten[-1].get_body(("plain",)).get_content()
    check("TIP VAN DE WEEK" in tekst and "ZO ZIET HET ERUIT" in tekst, "tekstversie mist blokken")
    # foto ophalen mislukt: de mail linkt dan naar Wikimedia en gaat gewoon de deur uit
    draai("proef", datetime(2027, 1, 6, 20, 0), env, foto=None)
    html = berichten[-1].get_body(("html",)).get_content()
    check("cid:foto" not in html and "wikimedia.org/" in html, "foto-terugval werkt niet")
    # zomertijd: 7:00 UTC = 9:00 lokaal
    draai("gepland", datetime(2027, 6, 6, 9, 0), env)
    check(verstuurd[-1] == ("koen@example.com, pete@example.com", f"Pete's Gierpost: {T(23)}"),
          f"zomer: {verstuurd[-1]}")
    # kerst-proef: kerstmail en daarna nr. 1, allebei alleen naar Koen; de site wordt ook gebouwd
    n = len(verstuurd)
    shutil.rmtree(gp.HIER / "_site", ignore_errors=True)
    draai("kerst-proef", datetime(2026, 12, 20, 20, 0), env)
    check((gp.HIER / "_site" / "index.html").exists(), "kerst-proef bouwt geen site (websitestap faalt dan)")
    check(len(verstuurd) == n + 2 and verstuurd[n] == ("koen@example.com", "[PROEF] Kerstpost van je gierzwaluwen")
          and verstuurd[n + 1][0] == "koen@example.com" and "Welkom bij" in verstuurd[n + 1][1],
          f"kerstproef: {verstuurd[n:]}")

# kerstmail al voor 27 december: dan gaat nr. 1 gewoon zondagochtend om negen uur
with tempfile.TemporaryDirectory() as tmp:
    gp.STAAT = Path(tmp) / "verzonden.json"
    n = len(verstuurd)
    draai("kerst", datetime(2026, 12, 24, 21, 0), env)
    check(len(verstuurd) == n + 1 and "zondag 27 december" in berichten[-1].get_body(("html",)).get_content(),
          "kerstmail op kerstavond")
    draai("gepland", datetime(2026, 12, 27, 9, 1), env)
    check(len(verstuurd) == n + 2 and verstuurd[-1][1].startswith("Pete's Gierpost: Welkom bij Pete's Gierpost"), "nr. 1 na kerstavond")

# te late zondagrun: maandag wordt ingehaald, dinsdag niet; 28 dec zonder kerstmail blijft stil
with tempfile.TemporaryDirectory() as tmp:
    gp.STAAT = Path(tmp) / "verzonden.json"
    n = len(verstuurd)
    draai("gepland", datetime(2026, 12, 28, 2, 37), env)
    check(len(verstuurd) == n, "nr. 1 ging op maandag zonder kerstmail")
    draai("gepland", datetime(2027, 1, 4, 2, 37), env)
    check(len(verstuurd) == n + 1 and verstuurd[-1] == ("koen@example.com, pete@example.com",
                                                        f"Pete's Gierpost: {T(1)}"), f"maandag inhalen: {verstuurd[n:]}")
    draai("gepland", datetime(2027, 1, 4, 9, 0), env)
    draai("gepland", datetime(2027, 1, 12, 9, 0), env)
    check(len(verstuurd) == n + 1, "dubbel of op dinsdag verstuurd")

if fouten:
    print("FOUT:\n- " + "\n- ".join(fouten))
    sys.exit(1)
print(f"Alles goed: {len(EDITIES)} edities, {len(verstuurd)} nepmails.")
