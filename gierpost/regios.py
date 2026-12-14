"""Waar de gierzwaluwen per fase ongeveer zitten.

Coördinaten zijn bewust grof: geolocators hebben een onnauwkeurigheid van
enkele honderden kilometers (Klaassen e.a. 2014). De weerdata wordt op deze
punten opgehaald.
"""

REGIOS = {
    "strijen": {"naam": "Strijen", "lat": 51.74, "lon": 4.55},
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

# Plaatsen in de buurt, voor 'waar valt deze week de meeste regen' (= waar is het eten).
IN_DE_BUURT = {
    "zo-afrika": [("Lilongwe", "Malawi", -13.96, 33.79), ("Blantyre", "Malawi", -15.79, 35.01),
                  ("Tete", "Mozambique", -16.16, 33.59), ("Lichinga", "Mozambique", -13.31, 35.24),
                  ("Nampula", "Mozambique", -15.12, 39.27)],
    "congo": [("Mbandaka", "DR Congo", 0.05, 18.26), ("Kisangani", "DR Congo", 0.52, 25.19),
              ("Kananga", "DR Congo", -5.90, 22.42), ("Kinshasa", "DR Congo", -4.32, 15.31),
              ("Ouesso", "Congo-Brazzaville", 1.61, 16.05)],
    "liberia": [("Monrovia", "Liberia", 6.30, -10.80), ("Gbarnga", "Liberia", 7.00, -9.47),
                ("Zwedru", "Liberia", 6.07, -8.13), ("Freetown", "Sierra Leone", 8.48, -13.23),
                ("Man", "Ivoorkust", 7.41, -7.55)],
    "sahel": [("Niamey", "Niger", 13.51, 2.11), ("Maradi", "Niger", 13.50, 7.10),
              ("Ouagadougou", "Burkina Faso", 12.37, -1.52), ("Sokoto", "Nigeria", 13.06, 5.24),
              ("Gao", "Mali", 16.27, -0.04)],
}

# (lat, lon)-punten van de gemiddelde route, naar de beschrijving in Klaassen e.a. 2014
ROUTE_HERFST = [
    (51.74, 4.55), (46.5, 2.0), (40.0, -3.7), (35.0, -3.5), (28.0, -4.0),
    (22.0, -2.5), (17.0, -1.5), (13.8, 3.0), (8.0, 12.0), (-1.0, 21.0),
]
ROUTE_WINTER = [(-1.0, 21.0), (-8.0, 28.5), (-14.5, 34.5)]
ROUTE_VOORJAAR = [
    (-1.0, 21.0), (2.5, 3.0), (6.5, -9.5), (14.0, -11.0), (22.0, -10.0),
    (31.5, -7.0), (40.0, -3.7), (46.5, 2.0), (51.74, 4.55),
]
