"""Datums: welke editie hoort bij vandaag, welk nummer, en de aftelklok."""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Amsterdam")
START = date(2026, 12, 27)          # editie 1
VERZENDUUR = 9                      # zondag 09:00 Nederlandse tijd

# Gemiddelden van de Nederlandse loggervogels (Klaassen e.a. 2014)
AANKOMST = (5, 8)                   # 8 mei
VERTREK = (7, 23)                   # 23 juli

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


def aftellen(zondag: date) -> str:
    """Eén zin over hoe lang het nog duurt tot ze komen of gaan."""
    jaar = zondag.year
    aankomst = date(jaar, *AANKOMST)
    vertrek = date(jaar, *VERTREK)
    if aankomst <= zondag <= vertrek:
        nog = (vertrek - zondag).days
        al = (zondag - aankomst).days
        if nog <= 0:
            return "Rond deze tijd vertrekken ze gemiddeld. Kijk vanavond nog even omhoog."
        return (f"Ze zijn gemiddeld {al} dagen terug. Nog ongeveer {nog} dagen tot "
                f"het gemiddelde vertrek (23 juli).")
    doel = aankomst if zondag < aankomst else date(jaar + 1, *AANKOMST)
    dagen = (doel - zondag).days
    if dagen <= 7:
        return "Gemiddeld komen ze deze week aan (8 mei). Ogen open boven de stal."
    return f"Nog {dagen} dagen tot ze gemiddeld boven Strijen gieren (8 mei)."
