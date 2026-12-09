"""Live weer via Open-Meteo (gratis, geen sleutel). Faalt stil: geen data = geen blokje."""
import json
import math
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.open-meteo.com/v1/forecast"
VELDEN = ("precipitation_sum,temperature_2m_max,temperature_2m_min,"
          "wind_speed_10m_max,wind_direction_10m_dominant,sunset")

WINDNAMEN = ["noorden", "noordoosten", "oosten", "zuidoosten",
             "zuiden", "zuidwesten", "westen", "noordwesten"]


def haal(lat: float, lon: float, pogingen: int = 3):
    query = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "daily": VELDEN,
        "timezone": "auto", "past_days": 7, "forecast_days": 7,
    })
    for _ in range(pogingen):
        try:
            with urllib.request.urlopen(f"{API}?{query}", timeout=20) as r:
                data = json.load(r)
            return _ordenen(data)
        except Exception:  # netwerk, json, wat dan ook: dan maar zonder weer
            continue
    return None


def _ordenen(data):
    d = data["daily"]
    offset = data.get("utc_offset_seconds", 0)
    vandaag = (datetime.now(timezone.utc) + timedelta(seconds=offset)).date().isoformat()
    i = d["time"].index(vandaag)

    def kol(naam, van, tot):
        return [x for x in d[naam][van:tot] if x is not None]

    def regen(van, tot):  # ontbrekende dag telt als droog, zodat de dagen gelijk blijven lopen
        return [x or 0.0 for x in d["precipitation_sum"][van:tot]]

    return {
        "regen_vorige": round(sum(regen(max(0, i - 7), i)), 1),
        "regen_komend": round(sum(regen(i, i + 7)), 1),
        "tmax": kol("temperature_2m_max", i, i + 7),
        "regen_dagen": regen(i, i + 7),
        "wind_snelheid": kol("wind_speed_10m_max", i, i + 3),
        "wind_richting": kol("wind_direction_10m_dominant", i, i + 3),
        "zonsondergang": (d["sunset"][i] or "")[11:16],
    }


def _gemiddelde_richting(richtingen, gewichten):
    x = sum(w * math.cos(math.radians(r)) for r, w in zip(richtingen, gewichten))
    y = sum(w * math.sin(math.radians(r)) for r, w in zip(richtingen, gewichten))
    return math.degrees(math.atan2(y, x)) % 360


def windnaam(graden: float) -> str:
    return WINDNAMEN[int(((graden + 22.5) % 360) // 45)]


def blok_regen(w, regio_naam):
    if not w:
        return None
    v, k = w["regen_vorige"], w["regen_komend"]
    if v >= 25:
        duiding = "Nat dus, en dat is goed nieuws: na een bui vliegen er massaal insecten uit."
    elif v >= 5:
        duiding = "Wisselvallig. Er valt wat te halen."
    else:
        duiding = "Droog daar. Dan zitten ze waarschijnlijk een eind verderop, waar de buien wel vallen."
    return (f"Regenmeter {regio_naam}: de afgelopen week {v:.0f} mm, "
            f"voor de komende week verwacht {k:.0f} mm. {duiding}")


def blok_wind(w, regio_naam, koers: float, koers_naam: str):
    if not w or not w["wind_richting"]:
        return None
    snel = w["wind_snelheid"] or [1] * len(w["wind_richting"])
    van = _gemiddelde_richting(w["wind_richting"], snel)
    naar = (van + 180) % 360
    verschil = abs((naar - koers + 180) % 360 - 180)
    if verschil <= 60:
        soort = "rugwind. Daar vliegen ze graag op"
    elif verschil >= 120:
        soort = "tegenwind. Dan wordt het afwachten of tegen de wind in buffelen"
    else:
        soort = "zijwind. Niet ideaal, niet rampzalig"
    return (f"Wind boven {regio_naam} de komende dagen: uit het {windnaam(van)}, "
            f"tot {max(snel):.0f} km/u. Voor een gierzwaluw op weg naar het {koers_naam} "
            f"is dat {soort}.")


def blok_heinenoord(w):
    if not w or not w["tmax"]:
        return None
    t, r = w["tmax"], w["regen_komend"]
    koudnat = sum(1 for tm, rr in zip(t, w["regen_dagen"]) if tm < 15 and rr >= 2)
    bereik = (f"rond de {min(t):.0f}" if round(min(t)) == round(max(t))
              else f"{min(t):.0f} tot {max(t):.0f}")
    zin = f"Komende week in Heinenoord: overdag {bereik} °C en in totaal {r:.0f} mm regen."
    if koudnat >= 2:
        zin += (" Dat wordt sappelen: bij koud en nat weer vliegen er weinig insecten, en "
                "dan halen de ouders hun eten soms van heel ver.")
    elif sum(t) / len(t) >= 22 and r < 5:
        zin += " Warm en droog: topweer om te jagen."
    else:
        zin += " Gewoon Hollands weer. Daar zijn ze op gebouwd."
    return zin


def blok_lokker(w):
    ondergang = w["zonsondergang"] if w and w.get("zonsondergang") else None
    tot = f"zonsondergang ({ondergang})" if ondergang else "zonsondergang"
    return (f"Lokker: vandaag tot 13:00 en van 18:00 tot {tot}. "
            "Zit er al een paar in een kast, dan mag hij daar uit.")
