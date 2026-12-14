"""Live weer via Open-Meteo (gratis, geen sleutel). Faalt stil: geen data = geen blokje."""
import json
import math
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

API = "https://api.open-meteo.com/v1/forecast"
VELDEN = ("precipitation_sum,temperature_2m_max,temperature_2m_min,"
          "wind_speed_10m_max,wind_direction_10m_dominant,sunset,sunshine_duration,weather_code")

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
        "zon": [x / 3600 for x in kol("sunshine_duration", i, i + 7)],
        "onweer": sum(1 for x in kol("weather_code", i, i + 7) if x >= 95),
    }


def _gemiddelde_richting(richtingen, gewichten):
    x = sum(w * math.cos(math.radians(r)) for r, w in zip(richtingen, gewichten))
    y = sum(w * math.sin(math.radians(r)) for r, w in zip(richtingen, gewichten))
    return math.degrees(math.atan2(y, x)) % 360


def windnaam(graden: float) -> str:
    return WINDNAMEN[int(((graden + 22.5) % 360) // 45)]


def _bereik(t):
    return (f"rond de {min(t):.0f}" if round(min(t)) == round(max(t))
            else f"{min(t):.0f} tot {max(t):.0f}")


def _zon(w):
    z = w.get("zon") or []
    return sum(z) / len(z) if z else None


def blok_regen(w, regio_naam, plekken=(), thuis=None):
    """Een paar regels over het weer waar ze zitten. plekken: [(naam, land, weer)] in de buurt."""
    if not w:
        return []
    regels = []
    zon = _zon(w)
    if w.get("tmax"):
        zin = f"Rond {regio_naam}: overdag {_bereik(w['tmax'])} °C"
        zin += f", gemiddeld {zon:.0f} uur zon per dag." if zon is not None else "."
        regels.append(zin)
    v, k, onweer = w["regen_vorige"], w["regen_komend"], w.get("onweer", 0)
    zin = f"Afgelopen week {v:.0f} mm regen, voor de komende week {k:.0f} mm verwacht"
    zin += f", met op {onweer} {'dag' if onweer == 1 else 'dagen'} onweer. " if onweer else ". "
    if max(v, k) >= 25:
        zin += "Nat dus, en dat is goed nieuws: na een bui komen er massaal insecten van de grond en uit het water."
    elif max(v, k) >= 5:
        zin += "Wisselvallig. Er valt wat te halen."
    else:
        zin += "Droog. Dan zitten ze waarschijnlijk een eind verderop, waar de buien wel vallen."
    if onweer:
        zin += " En onweer is extra goed: de opstijgende lucht tilt insecten hoog de lucht in, waar gierzwaluwen jagen."
    regels.append(zin)
    metdata = [(naam, land, pw) for naam, land, pw in plekken if pw]
    if metdata:
        naam, land, pw = max(metdata, key=lambda x: x[2]["regen_komend"])
        if pw["regen_komend"] >= 10:
            regels.append(f"Het natst wordt het de komende week rond {naam} ({land}): "
                          f"{pw['regen_komend']:.0f} mm. Daar is waarschijnlijk het meest te halen.")
        elif all(x[2]["regen_komend"] < 5 for x in metdata):
            regels.append("Ook verder in de buurt valt weinig regen. Dan trekken ze vaak verder, "
                          "achter de buien aan.")
    if thuis and thuis.get("tmax"):
        tz = _zon(thuis)
        zin = f"Ter vergelijking, Strijen: overdag {_bereik(thuis['tmax'])} °C"
        zin += f" en {tz:.0f} uur zon per dag." if tz is not None else "."
        if sum(thuis["tmax"]) / len(thuis["tmax"]) < 10:
            zin += " Ze zitten daar zo gek nog niet."
        regels.append(zin)
    return regels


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
    zin = (f"Wind boven {regio_naam} de komende dagen: uit het {windnaam(van)}, "
           f"tot {max(snel):.0f} km/u. Voor een gierzwaluw op weg naar het {koers_naam} "
           f"is dat {soort}.")
    if w.get("tmax"):
        zon = _zon(w)
        zin += (f" Verder overdag {_bereik(w['tmax'])} °C"
                + (f", {zon:.0f} uur zon per dag" if zon is not None else "")
                + f" en {w['regen_komend']:.0f} mm regen in de komende week.")
    return zin


def blok_strijen(w):
    if not w or not w["tmax"]:
        return None
    t, r = w["tmax"], w["regen_komend"]
    koudnat = sum(1 for tm, rr in zip(t, w["regen_dagen"]) if tm < 15 and rr >= 2)
    zon = _zon(w)
    zin = (f"Komende week in Strijen: overdag {_bereik(t)} °C"
           + (f", gemiddeld {zon:.0f} uur zon per dag" if zon is not None else "")
           + f" en in totaal {r:.0f} mm regen.")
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
