"""Datums: welke editie hoort bij vandaag, welk nummer, en de aftelklok."""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Amsterdam")
START = date(2026, 12, 27)          # editie 1
VERZENDUUR = 9                      # zondag 09:00 Nederlandse tijd

# Gemiddelden van de Nederlandse loggervogels (Klaassen e.a. 2014)
AANKOMST = (5, 8)                   # 8 mei
VERTREK = (7, 23)                   # 23 juli

# Medianen uit de Nederlandse kastcamera's, 376 broedsels 2003-2012 (bron "camera")
MIJLPALEN = [
    ((5, 19), "ligt er in een gemiddelde kast het eerste ei"),
    ((6, 10), "komt in een gemiddelde kast het eerste jong uit"),
    ((7, 22), "vliegen in een gemiddelde kast de laatste jongen uit"),
]

MAANDEN = ["januari", "februari", "maart", "april", "mei", "juni", "juli",
           "augustus", "september", "oktober", "november", "december"]


def nu() -> datetime:
    return datetime.now(TZ)


def laatste_zondag(d: date) -> date:
    """De meest recente zondag op of vóór d."""
    return d - timedelta(days=(d.weekday() + 1) % 7)


def iso_week(zondag: date) -> int:
    return zondag.isocalendar().week


def editie_week(zondag: date) -> int:
    """De zondagmail gaat over de week die erop volgt: ISO-week van de maandag erna.
    (Zo valt 'Welkom thuis' op de zondag na 8 mei, niet een week later.)"""
    return iso_week(zondag + timedelta(days=1))


def nummer(zondag: date) -> int:
    """Editienummer; 0 of lager betekent: vóór de start (proefnummer)."""
    return (zondag - START).days // 7 + 1


def mooie_datum(d: date) -> str:
    return f"{d.day} {MAANDEN[d.month - 1]}"


def _over(dagen: int) -> str:
    return {0: "Vandaag", 1: "Morgen"}.get(dagen, f"Over ongeveer {dagen} dagen")


def aftellen(zondag: date) -> str:
    """Eén of twee zinnen over hoe lang het nog duurt tot ze komen, broeden of gaan."""
    jaar = zondag.year
    aankomst = date(jaar, *AANKOMST)
    vertrek = date(jaar, *VERTREK)
    if aankomst <= zondag <= vertrek:
        nog = (vertrek - zondag).days
        al = (zondag - aankomst).days
        if nog <= 0:
            return "Rond deze tijd vertrekken ze gemiddeld. Kijk vanavond nog even omhoog."
        terug = {0: "Gemiddeld komen ze vandaag aan.",
                 1: "Ze zijn gemiddeld sinds gisteren terug."}.get(
                     al, f"Ze zijn gemiddeld {al} dagen terug.")
        for (maand, dag), wat in MIJLPALEN:
            mijlpaal = date(jaar, maand, dag)
            if mijlpaal >= zondag:
                dagen = (mijlpaal - zondag).days
                return f"{terug} {_over(dagen)} {wat} ({mooie_datum(mijlpaal)})."
        return (f"{terug} Nog ongeveer {nog} dagen tot "
                f"het gemiddelde vertrek (23 juli).")
    dagen = dagen_tot_terug(zondag)
    if dagen <= 7:
        return "Gemiddeld komen ze deze week aan (8 mei). Ogen open boven de stal."
    return f"Nog {dagen} nachtjes slapen tot ze gemiddeld boven Strijen gieren (8 mei)."


def dagen_tot_terug(d: date) -> int:
    """Dagen tot de eerstvolgende gemiddelde aankomst (8 mei)."""
    doel = date(d.year, *AANKOMST)
    if d > doel:
        doel = date(d.year + 1, *AANKOMST)
    return (doel - d).days
