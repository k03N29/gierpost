"""Waar de stip op het kaartje van elke week staat.

Per ISO-week óf een vaste plek (een sleutel uit regios.py), óf een punt onderweg op een
traject. `bij` telt de knikpunten van dat traject: 2 is het derde punt, 2.35 is 35% van
punt 2 naar punt 3. Het stuk van het begin tot `bij` wordt op het kaartje dik getekend:
zo zie je de reis per week groeien.

Afgestemd op de tekst van de editie van die week (edities.py) en de gemiddelde datums uit
Klaassen e.a. 2014: vertrek 23 juli, Congo 6 september, eind oktober naar het zuidoosten,
23 februari terug in Congo, 8 april vertrek, 8 mei thuis.
"""
from .regios import REGIOS, ROUTE_HERFST, ROUTE_VOORJAAR, ROUTE_WINTER

TRAJECTEN = {
    "heen": ROUTE_HERFST,                           # Strijen -> Congo
    "winter": ROUTE_WINTER,                         # Congo -> Malawi/Mozambique
    "winter-terug": list(reversed(ROUTE_WINTER)),   # Malawi/Mozambique -> Congo
    "terug": ROUTE_VOORJAAR,                        # Congo -> Strijen
}

THUIS = "strijen"


def _plek(sleutel):
    return dict(plek=sleutel)


def _onderweg(traject, bij, label=None):
    return dict(traject=traject, bij=bij, label=label)


WEKEN = {}
for _wk in range(1, 54):
    WEKEN[_wk] = _plek("zo-afrika")
for _wk in range(9, 14):
    WEKEN[_wk] = _plek("congo")
for _wk in range(20, 31):
    WEKEN[_wk] = _plek(THUIS)
for _wk in range(37, 43):
    WEKEN[_wk] = _plek("congo")
WEKEN.update({
    7: _onderweg("winter-terug", 1, "Malawi → Congo"),
    8: _onderweg("winter-terug", 2, "Congobekken"),
    14: _onderweg("terug", 1, "Golf van Guinee"),
    15: _onderweg("terug", 2, "Liberia"),
    16: _onderweg("terug", 2.35, "Liberia"),
    17: _onderweg("terug", 5, "Marokko"),
    18: _onderweg("terug", 6.4, "Spanje"),
    19: _onderweg("terug", 8),                      # thuis: Strijen staat al op de kaart
    31: _onderweg("heen", 1, "Frankrijk"),
    32: _onderweg("heen", 2, "Spanje"),
    33: _onderweg("heen", 5, "Sahara"),
    34: _onderweg("heen", 7, "Niger (Sahel)"),
    35: _onderweg("heen", 7.6, "Niger → Congo"),
    36: _onderweg("heen", 9, "Congobekken"),
    43: _onderweg("winter", 0.4, "Congo → Malawi"),
    44: _onderweg("winter", 1.5, "Congo → Malawi"),
    45: _onderweg("winter", 2, "Malawi / Mozambique"),
})


def kaart_naam(week: int) -> str:
    return f"week-{week:02d}.png"


def positie(week: int) -> dict:
    """lat, lon, label (of None), spoor (afgelegde punten, of None) en traject (of None)."""
    w = WEKEN[week]
    if "plek" in w:
        r = REGIOS[w["plek"]]
        label = None if w["plek"] == THUIS else r["naam"]
        return dict(lat=r["lat"], lon=r["lon"], label=label, spoor=None, traject=None)
    punten = TRAJECTEN[w["traject"]]
    i = min(int(w["bij"]), len(punten) - 1)
    t = w["bij"] - i
    if t > 0 and i + 1 < len(punten):
        (a_lat, a_lon), (b_lat, b_lon) = punten[i], punten[i + 1]
        hier = (a_lat + t * (b_lat - a_lat), a_lon + t * (b_lon - a_lon))
        spoor = punten[:i + 1] + [hier]
    else:
        hier = punten[i]
        spoor = punten[:i + 1]
    return dict(lat=hier[0], lon=hier[1], label=w["label"], spoor=spoor, traject=w["traject"])
