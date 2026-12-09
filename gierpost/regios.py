"""Waar de gierzwaluwen per fase ongeveer zitten.

Coördinaten zijn bewust grof: geolocators hebben een onnauwkeurigheid van
enkele honderden kilometers (Klaassen e.a. 2014). De weerdata wordt op deze
punten opgehaald.
"""

REGIOS = {
    "heinenoord": {"naam": "Heinenoord", "lat": 51.82, "lon": 4.49},
    "frankrijk": {"naam": "Frankrijk", "lat": 46.5, "lon": 2.0},
    "spanje": {"naam": "Spanje", "lat": 40.0, "lon": -3.7},
    "marokko": {"naam": "Marokko", "lat": 31.5, "lon": -7.0},
    "sahara": {"naam": "Sahara", "lat": 22.0, "lon": -2.5},
    "sahel": {"naam": "Niger (Sahel)", "lat": 13.8, "lon": 3.0},
    "congo": {"naam": "Congobekken", "lat": -1.0, "lon": 21.0},
    "zo-afrika": {"naam": "Malawi / Mozambique", "lat": -14.5, "lon": 34.5,
                   "label_dx": -1.6, "label_ha": "right"},
    "golf": {"naam": "Golf van Guinee", "lat": 2.5, "lon": 3.0},
    "liberia": {"naam": "Liberia", "lat": 6.5, "lon": -9.5},
}

# (lat, lon)-punten van de gemiddelde route, naar de beschrijving in Klaassen e.a. 2014
ROUTE_HERFST = [
    (51.82, 4.49), (46.5, 2.0), (40.0, -3.7), (35.0, -3.5), (28.0, -4.0),
    (22.0, -2.5), (17.0, -1.5), (13.8, 3.0), (8.0, 12.0), (-1.0, 21.0),
]
ROUTE_WINTER = [(-1.0, 21.0), (-8.0, 28.5), (-14.5, 34.5)]
ROUTE_VOORJAAR = [
    (-1.0, 21.0), (2.5, 3.0), (6.5, -9.5), (14.0, -11.0), (22.0, -10.0),
    (31.5, -7.0), (40.0, -3.7), (46.5, 2.0), (51.82, 4.49),
]
