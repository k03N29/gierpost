"""Rendert de kaartjes voor Pete's Gierpost (eenmalig, bij het bouwen).

Gebruik: python3 tools/maak_kaarten.py pad/naar/countries.geojson
Maakt kaarten/week-01.png t/m week-53.png: per week de stip op de plek uit gierpost/route.py.
De wekelijkse run tekent niets: hij pakt alleen de PNG van die week.
Kaartdata: Natural Earth via world-atlas (publiek domein).
"""
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

HIER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HIER))
from gierpost.regios import REGIOS, ROUTE_HERFST, ROUTE_WINTER, ROUTE_VOORJAAR  # noqa: E402
from gierpost.route import WEKEN, kaart_naam, positie  # noqa: E402

ZEE = "#e6eef2"
LAND = "#f5f0e6"
GRENS = "#d8cdb8"
HERFST = "#c99a5b"
VOORJAAR = "#4f7f9e"
WINTER = "#9aa58c"
STIP = "#c0392b"
INKT = "#2b2b2b"

LON_MIN, LON_MAX, LAT_MIN, LAT_MAX = -22, 44, -22, 58


def teken_land(ax, geojson):
    for f in geojson["features"]:
        g = f["geometry"]
        if g is None:
            continue
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            ring = poly[0]
            xs = [p[0] for p in ring]
            if max(xs) - min(xs) > 180:  # polygonen over de datumgrens (Fiji, Rusland)
                continue
            if max(xs) < LON_MIN - 5 or min(xs) > LON_MAX + 5:
                continue
            ax.add_patch(Polygon(ring, closed=True, facecolor=LAND, edgecolor=GRENS, linewidth=0.35, zorder=1))


def lijn(ax, punten, kleur, stijl, breedte=1.6, alpha=0.9, zorder=3):
    ys = [p[0] for p in punten]
    xs = [p[1] for p in punten]
    ax.plot(xs, ys, color=kleur, linestyle=stijl, linewidth=breedte, alpha=alpha, zorder=zorder,
            solid_capstyle="round", dash_capstyle="round")


SPOORKLEUR = {"heen": HERFST, "terug": VOORJAAR, "winter": WINTER, "winter-terug": WINTER}


def nieuwe_kaart():
    """Lege figuur met de vaste maat en het vaste assenstelsel van alle kaartjes."""
    verhouding = (LAT_MAX - LAT_MIN) / (LON_MAX - LON_MIN) / math.cos(math.radians(18))
    fig = plt.figure(figsize=(6, 6 * verhouding), dpi=160)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(LON_MIN, LON_MAX)
    ax.set_ylim(LAT_MIN, LAT_MAX)
    ax.set_aspect(1 / math.cos(math.radians(18)))
    ax.axis("off")
    return fig, ax


def teken_week(ax, week):
    """Afgelegd stuk van de huidige reis (dik), plus de stip en het label van deze week."""
    p = positie(week)
    if p["spoor"] and len(p["spoor"]) > 1:
        lijn(ax, p["spoor"], SPOORKLEUR[p["traject"]], "-", breedte=3.6, alpha=1.0, zorder=4)
    ax.plot([p["lon"]], [p["lat"]], marker="o", markersize=17, color=STIP, alpha=0.18, zorder=6)
    ax.plot([p["lon"]], [p["lat"]], marker="o", markersize=8.5, color=STIP,
            markeredgecolor="white", markeredgewidth=1.6, zorder=7)
    if p["label"]:
        links = p["lon"] > 25  # rechts op de kaart is geen ruimte voor een label
        ax.text(p["lon"] + (-1.6 if links else 1.6), p["lat"] - 0.4, p["label"], fontsize=10,
                fontweight="bold", color=STIP, zorder=8, ha="right" if links else "left",
                va="center", fontfamily="DejaVu Sans",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="none", alpha=0.85))


def kaart(geojson, week, uit):
    fig, ax = nieuwe_kaart()
    ax.set_facecolor(ZEE)
    fig.patch.set_facecolor(ZEE)
    teken_land(ax, geojson)
    lijn(ax, ROUTE_HERFST, HERFST, (0, (4, 3)))
    lijn(ax, ROUTE_WINTER, WINTER, (0, (1, 2.5)), breedte=1.8)
    lijn(ax, ROUTE_VOORJAAR, VOORJAAR, "-")

    # Strijen altijd als vast punt
    hlat, hlon = REGIOS["strijen"]["lat"], REGIOS["strijen"]["lon"]
    ax.plot([hlon], [hlat], marker="s", markersize=5, color=INKT, zorder=5)
    ax.text(hlon + 1.2, hlat + 0.6, "Strijen", fontsize=8, color=INKT, zorder=6,
            fontfamily="DejaVu Sans")

    teken_week(ax, week)

    # legenda
    ax.plot([-20.5, -17.5], [-17.2, -17.2], color=HERFST, linestyle=(0, (4, 3)), linewidth=1.6)
    ax.text(-17, -17.2, "heen (juli–sept)", fontsize=7, va="center", color=INKT)
    ax.plot([-20.5, -17.5], [-19.0, -19.0], color=WINTER, linestyle=(0, (1, 2.5)), linewidth=1.8)
    ax.text(-17, -19.0, "winterreis (okt–feb)", fontsize=7, va="center", color=INKT)
    ax.plot([-20.5, -17.5], [-20.8, -20.8], color=VOORJAAR, linewidth=1.6)
    ax.text(-17, -20.8, "terug (april–mei)", fontsize=7, va="center", color=INKT)
    ax.text(43, -21, "Route naar Klaassen e.a. (2014), gemiddeld en geschat",
            fontsize=5.5, color="#7a7a7a", ha="right", va="bottom")

    fig.savefig(uit, dpi=160, facecolor=ZEE)
    plt.close(fig)
    try:  # kleiner bestand voor in de mail
        from PIL import Image
        Image.open(uit).convert("RGB").quantize(colors=256, method=Image.Quantize.FASTOCTREE).save(uit, optimize=True)
    except ImportError:
        pass


def main():
    geojson = json.loads(Path(sys.argv[1]).read_text())
    uitmap = HIER / "kaarten"
    uitmap.mkdir(exist_ok=True)
    for week in sorted(WEKEN):
        kaart(geojson, week, uitmap / kaart_naam(week))
        print("kaart:", kaart_naam(week))


if __name__ == "__main__":
    main()
