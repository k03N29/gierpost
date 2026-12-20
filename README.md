# Pete's Gierpost

Elke zondag om 9:00 een mail aan Pete: waar zijn de gierzwaluwen nu ongeveer, wat doen ze daar,
en welk weer hebben ze er. Plus een site met alle edities. Kost €0 en draait zonder Claude.

## Hoe het werkt

- `gierpost/edities.py`: 53 vooraf geschreven edities, één per ISO-week, met bronnen. De
  zondagmail gaat over de week die erop volgt (ISO-week van de maandag erna), zodat bijvoorbeeld
  'Welkom thuis' op de zondag na 8 mei valt. De allereerste mail (27 december 2026) krijgt de
  welkomsttekst `EERSTE`.
- `kaarten/week-01.png` t/m `week-53.png`: per week een kaartje. De stip schuift mee over de
  route en tijdens de trek is het afgelegde stuk dik getekend. Waar de stip per week staat:
  `gierpost/route.py`.
- `gierpost/plekken.py`: per week een foto van ongeveer waar de vogels zitten, met een weetje
  over die plek. Waar het kan een gierzwaluw zelf, op die plek (iNaturalist, uitsnede in
  `beeld/plekken/`); anders een plaatje van Wikimedia Commons dat bij het versturen wordt
  opgehaald. Maker en licentie staan eronder.
- `beeld/`: het logo (kop van mail en site, tabblad-icoon), de gierzwaluw met kerstmuts en de
  fotouitsnedes per week.
- `gierpost/tips.py`: per week een tip voor thuis in Strijen (kasten, lokken, hitte, live
  meekijken), gebaseerd op het advies van de KNNV Werkgroep Gierzwaluw.
- Elke zondag draait GitHub Actions `python3 -m gierpost --modus gepland`. Dat script pakt de
  editie van die week, haalt het weer op de plek van de vogels op (Open-Meteo, gratis: regen,
  temperatuur, zon, onweer, de natste plek in de buurt en Strijen ter vergelijking), en mailt via
  Gmail. Valt het weer uit, dan gaat de mail zonder weerblokje.
- `staat/verzonden.json` onthoudt wat er al verstuurd is, zodat er nooit dubbel gemaild wordt.
- De site (GitHub Pages) wordt bij elke run opnieuw gebouwd.
- Vóór 27 december 2026 gaan geplande mails alléén naar `GMAIL_ADDRESS`, als proef. Pete krijgt
  pas iets vanaf editie 1.

## Secrets (Settings → Secrets and variables → Actions)

| Naam | Waarde |
|---|---|
| `GMAIL_ADDRESS` | het Gmail-adres dat verstuurt |
| `GMAIL_APP_PASSWORD` | app-wachtwoord van dat account (16 tekens) |
| `RECIPIENTS` | ontvangers, komma-gescheiden, bijv. `koen@gmail.com,pete@...` |

## Handmatig iets doen

Actions → Pete's Gierpost → Run workflow, en kies:
- **proef**: stuurt nu een proefmail naar `GMAIL_ADDRESS`. Vul je bij *week* een nummer in
  (1-53), dan krijg je de editie van die week; leeg laten = de editie van komende zondag.
- **nu**: stuurt de editie van afgelopen zondag alsnog naar `RECIPIENTS` (als die nog niet ging).
  Meestal hoeft dat niet: GitHub start geplande runs soms uren te laat, daarom staan er op zondag
  meerdere runs en geldt maandag als inhaaldag.
- **site**: werkt alleen de site bij.
- **kerst-proef**: stuurt de kerstmail en anderhalve minuut later nr. 1 naar `GMAIL_ADDRESS`,
  precies zoals Pete ze krijgt.
- **kerst-ECHT**: stuurt de kerstmail naar `RECIPIENTS`. Kan maar één keer; daarna doet hij niks meer.
  Op of na zondag 27 december komt nr. 1 anderhalve minuut later mee. Op 27 december zelf gaat
  nr. 1 daarom niet om negen uur 's ochtends, maar pas als je op **kerst-ECHT** drukt (zo bederf je de
  verrassing niet). De tekst staat in `gierpost/kerst.py`.

Vanaf je telefoon kan het ook: in de app GitHub Mobile via de repository → Actions → Workflows →
Pete's Gierpost → Run workflow, of in de browser op github.com (zelfde weg).

## Als GitHub je mailt dat een run mislukt is

1. Open de mislukte run en lees de foutregel van de stap "Gierpost".
2. **"Gmail weigert het app-wachtwoord"**: je Google-wachtwoord is veranderd. Maak een nieuw
   app-wachtwoord en zet het in `GMAIL_APP_PASSWORD`. Daarna Run workflow → **nu**.
3. **"Versturen mislukt na 3 pogingen"**: tijdelijk netwerkprobleem. Run workflow → **nu**.
4. **Alleen de Pages-stap faalt**: de mail is wel verstuurd. Check of Settings → Pages op
   "GitHub Actions" staat.
5. Melding dat de workflow is uitgeschakeld wegens inactiviteit: Actions → Pete's Gierpost →
   Enable workflow. (Zou niet moeten gebeuren: elke week komt er een commit bij.)

## Ontvangers wijzigen of stoppen

- Iemand erbij of eraf: pas het secret `RECIPIENTS` aan.
- Stoppen: Actions → Pete's Gierpost → ⋯ → Disable workflow.

## Na een jaar

De edities zijn per week van het jaar, dus vanaf januari 2028 komen ze terug. Wil je een nieuwe
jaargang: laat Claude `gierpost/edities.py` herschrijven, en draai daarna
`python3 tests/test_gierpost.py`.

## Lokaal testen

```
python3 tests/test_gierpost.py                          # alles droog, zonder netwerk of mail
python3 -m gierpost --modus voorbeeld --datum 2027-06-20  # mail + site als HTML in _voorbeeld/ en _site/
```

Kaartjes opnieuw maken (alleen nodig als de route verandert): `tools/maak_kaarten.py`.

Bronnen: zie `gierpost/bronnen.py`. Route en datums vooral uit Klaassen e.a. 2014 (Limosa).
Weer: Open-Meteo. Kaart: Natural Earth.
