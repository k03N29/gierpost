"""Tip van de week: iets wat je in Strijen kunt doen, passend bij het moment in het jaar.

Advies over kasten, lokken, hitte, bescherming en gevonden vogels volgt de KNNV Werkgroep
Gierzwaluw (gierzwaluw.knnv.nl). Elke tip: (tekst, link).
"""
KNNV = "https://gierzwaluw.knnv.nl/"

TIPS = {
    # Winter: ze zitten in zuidoostelijk Afrika, de kasten zijn leeg. Klustijd.
    52: ("Zet de site van de KNNV Werkgroep Gierzwaluw in je favorieten. Daar staat alles over "
         "nestkasten, lokken en wat je doet als je een gierzwaluw vindt.", KNNV),
    53: ("Goed voornemen: één kast erbij. Gierzwaluwen broeden graag in groepjes, dus een kast naast "
         "een bewoonde plek heeft de meeste kans.", KNNV + "nestkasten-voor-de-gierzwaluw/"),
    1: ("Winter is klusweer. Zelf een gierzwaluwkast bouwen? De KNNV heeft bouwtekeningen en uitleg "
        "over het ophangen.", KNNV + "nestkast-voor-gierzwaluw-zelf-maken-en-ophangen/"),
    2: ("Een camera in de kast laat je de hele zomer meekijken, van het eerste ei tot het uitvliegen. "
        "Inbouwen kan nu het best: de kasten zijn leeg.", KNNV + "nesten-monitoren-met-een-camera/"),
    3: ("Hangt er ergens een spreeuwenkast? Gierzwaluwen kruipen daar soms in en komen er niet meer "
        "uit, omdat de wanden te glad zijn. Maak de binnenkant ruw met een beitel of stanleymes.",
        KNNV + "veelgestelde-vragen-faq/"),
    4: ("Eind januari is de Nationale Tuinvogeltelling: een half uur tellen welke vogels er in de "
        "tuin zitten. Gierzwaluwen tel je niet, maar je kijkt meteen even naar de kasten.",
        "https://www.vogelbescherming.nl/tuinvogeltelling"),
    5: ("Een valk weren kan niet en hoeft niet: de boomvalk is snel genoeg om af en toe een "
        "gierzwaluw in de lucht te pakken, dat hoort erbij. Wat wel helpt: hang kasten hoog, waar "
        "katten niet bij kunnen.", KNNV + "nestkasten-voor-de-gierzwaluw/"),
    6: ("Hangt een kast in de volle zon? Onder dakpannen en in kasten kan het 20 tot 30 graden warmer "
        "worden dan buiten, en boven de 40 graden wordt het gevaarlijk. Hang kasten op het noorden of "
        "oosten, of onder een flinke overstek.", KNNV + "temperatuur-in-nestruimtes-voor-gierzwaluwen/"),
    7: ("Gierzwaluwen schieten in volle vaart hun nest in. Hangen er takken of klimop voor een kast? "
        "Snoei ze nu, ruim voor het broedseizoen.", KNNV + "nestkasten-voor-de-gierzwaluw/"),
    8: ("Test de lokinstallatie: werkt de speaker nog, staat de tijdschakelaar goed? De KNNV heeft "
        "lokgeluiden om gratis te downloaden.", KNNV + "lokgeluiden-voor-gierzwaluwen/"),
    9: ("Geef elke kast een nummer en maak er een plattegrondje van. Dan kun je deze zomer per kast "
        "bijhouden wat er gebeurt.", KNNV + "inventariseren-van-nestplaatsen/"),
    10: ("Liever een kast kopen dan bouwen? De KNNV zet op een rij welk type geschikt is voor welke "
         "plek aan een huis.", KNNV + "nestkast-voor-de-gierzwaluw-kopen-en-ophangen/"),
    11: ("Gaat iemand in de buurt bouwen of een gevel vernieuwen? Tip dan de neststeen: een nestkast "
         "die in de muur wordt ingemetseld en zo goed als onzichtbaar is.",
         KNNV + "neststenen-voor-gierzwaluwen/"),
    12: ("Vertel het verder. De KNNV heeft folders en brochures over gierzwaluwen, handig voor de "
         "buren, de school of de kerk.", KNNV + "folders-en-brochures/"),
    13: ("Nieuwe kast? Hang hem nu op. De eersten kunnen eind april al boven Strijen vliegen.",
         KNNV + "veelgestelde-vragen-faq/"),
    # Voorjaarstrek
    14: ("Volg de trek: op trektellen.nl zie je per telpost hoeveel vogels er die dag langskwamen, "
         "van Spanje tot Nederland.", "https://www.trektellen.nl/"),
    15: ("Op EuroBirdPortal kun je op een kaart van Europa zien hoe de gierzwaluwen week na week "
         "noordwaarts schuiven.", "https://eurobirdportal.org/ebp/en/"),
    16: ("Kijk even naar de daken in de buurt. Zijn er sinds vorig jaar gaten dichtgemaakt of "
         "vogelschroten onder de pannen gezet? Dan kunnen gierzwaluwen er niet meer in.",
         KNNV + "dakpannen/"),
    17: ("Beleef de Lente van Vogelbescherming heeft een gierzwaluwcamera. Zet hem in je favorieten: "
         "zodra de bewoners terug zijn, kijk je live mee.", "https://www.vogelbescherming.nl/beleefdelente"),
    18: ("Zie je de eerste? Meld hem op waarneming.nl. Zo laten alle eerste waarnemingen samen zien "
         "wanneer de gierzwaluwen terug zijn.", "https://waarneming.nl/"),
    # Zomer in Strijen
    19: ("Ga vanavond rond zonsondergang eens buiten staan. Dan jagen ze in groepjes gillend langs de "
         "daken.", KNNV + "de-gierzwaluw-levenswijze/"),
    20: ("Laat de kasten nu met rust: niet meer openmaken tot de jongen uitgevlogen zijn. Wie wil "
         "meekijken, doet dat met een camera.", KNNV + "nesten-monitoren-met-een-camera/"),
    21: ("Lokken werkt het best met afwisseling: verschillende geluiden met stukjes stilte ertussen, "
         "niet te hard en niet de hele dag. Zo blijven de vogels nieuwsgierig en de buren tevreden.",
         KNNV + "lokgeluiden-voor-gierzwaluwen/"),
    22: ("Tel 's avonds de invliegers: ga op een vaste plek staan en schrijf op welke kast een "
         "gierzwaluw in vliegt. Zo weet je welke kasten bezet zijn.", KNNV + "inventariseren-van-nestplaatsen/"),
    23: ("Gierzwaluw op de grond gevonden? Nooit opgooien! Zet hem in een doos met luchtgaatjes en "
         "breng hem naar een vogelopvang. Adressen staan op vogeltrekstation.nl.",
         "https://www.vogeltrekstation.nl/"),
    24: ("Hittegolf op komst? Een plank of doek als tijdelijke schaduw boven een kast in de volle zon "
         "kan veel schelen. Laat de opening vrij. Boven de 40 graden wordt het gevaarlijk voor de jongen.",
         KNNV + "temperatuur-in-nestruimtes-voor-gierzwaluwen/"),
    25: ("Een tuin vol inheemse bloemen levert insecten op, en dus voer voor gierzwaluwen. Laat ook "
         "eens een stukje gras lang staan.", KNNV + "de-gierzwaluw-levenswijze/"),
    26: ("Waar vliegen ze nog meer in? Loop 's avonds een rondje door het dorp en geef nestplekken "
         "door: de KNNV legt uit hoe je ze telt.", KNNV + "inventariseren-van-nestplaatsen/"),
    27: ("Vanaf zo'n 10 juli vliegen de eerste jongen uit, vaak 's avonds. Ze komen niet terug: een "
         "uitgevlogen jong is meteen zelfstandig en gaat zo naar Afrika.", KNNV + "veelgestelde-vragen-faq/"),
    28: ("Nu vliegen er veel jonge zoekers langs de kasten, op zoek naar een plek voor volgend jaar. "
         "Dit is het moment voor de lokker.", KNNV + "lokgeluiden-voor-gierzwaluwen/"),
    29: ("Schrijf op wanneer je de laatste jongen ziet uitvliegen en hoeveel kasten bezet waren. "
         "Volgend jaar is het leuk om te vergelijken.", KNNV + "onderzoek-nest-tellingen/"),
    30: ("De meesten vertrekken eind juli. Noteer je laatste waarneming en meld hem op waarneming.nl.",
         "https://waarneming.nl/"),
    # Najaarstrek
    31: ("Zijn ze weg? Zet de lokker uit, tenzij er nog een nest bezet is: sommige jongen vliegen pas "
         "in augustus of zelfs september uit.", KNNV + "veelgestelde-vragen-faq/"),
    32: ("Nog gierzwaluwen in augustus? Dat kunnen late broeders zijn, of trekkers uit Scandinavië "
         "die op doorreis zijn.", KNNV + "de-gierzwaluw-levenswijze/"),
    33: ("Gierzwaluw of zwaluw? Boerenzwaluwen en huiszwaluwen blijven tot in september. Een "
         "gierzwaluw is helemaal donker en zit nooit op een draad.", KNNV + "de-gierzwaluw/"),
    34: ("Had je een camera in de kast? Kijk de beelden terug en bewaar het mooiste fragment voor de "
         "winter.", KNNV + "nesten-monitoren-met-een-camera/"),
    35: ("Ken je iemand met een gierzwaluwhart? Stuur deze mail eens door.", KNNV),
    36: ("Voor de herfststormen: kijk of alle kasten nog stevig vastzitten.",
         KNNV + "nestkast-voor-gierzwaluw-zelf-maken-en-ophangen/"),
    # Herfst in Congo
    37: ("Dak of gevel aanpakken? Nu kan het: van september tot april mag je renoveren, als de "
         "nestplekken op precies dezelfde plek terugkomen. Maak vooraf foto's van waar ze zitten.",
         KNNV + "veelgestelde-vragen-faq/"),
    38: ("Nesten van gierzwaluwen zijn het hele jaar beschermd, ook als de vogels in Afrika zitten. "
         "Weet de woningcorporatie of de gemeente dat er in jouw straat gierzwaluwen broeden?",
         KNNV + "wettelijke-bescherming-van-de-gierzwaluw/"),
    39: ("Maak een seizoensverslag: hoeveel kasten waren bezet, hoeveel jongen vlogen uit, wanneer "
         "zag je de eerste en de laatste?", KNNV + "onderzoek-nest-tellingen/"),
    40: ("Meer doen? De KNNV Werkgroep Gierzwaluw telt nesten, adviseert bij renovaties en geeft "
         "voorlichting. Iedereen kan meedoen.", KNNV + "lid-worden/"),
    41: ("Plantseizoen: zaai of plant nu inheemse bloemen en struiken. Meer insecten in de zomer "
         "betekent meer voer.", KNNV + "de-gierzwaluw-levenswijze/"),
    42: ("Mis je het geluid? Op xeno-canto staan opnames van gierzwaluwen van over de hele wereld.",
         "https://xeno-canto.org/species/Apus-apus"),
    43: ("Schoonmaaktijd. Laat het nestkommetje van de gierzwaluwen liggen, want dat gebruiken ze "
         "opnieuw. Hebben er spreeuwen of mussen in gezeten, ruim dan hun nest op en maak gladde "
         "wanden ruw.", KNNV + "veelgestelde-vragen-faq/"),
    # Winter in zuidoostelijk Afrika
    44: ("Hoe zit het met de nestkasten op andere huizen in het dorp? Een kast onder een dakgoot of "
         "dakrand kan ook, de KNNV legt uit hoe.",
         KNNV + "nestkasten-voor-gierzwaluwen-onder-dakgoot-of-horizontale-dakrand/"),
    45: ("Gaat de woningcorporatie of de gemeente in de buurt renoveren? Laat ze op tijd weten dat er "
         "gierzwaluwen broeden.", KNNV + "bouw-bedrijven-en-renovatie/"),
    46: ("Zoek Strijen eens op op waarneming.nl: hoeveel gierzwaluwen werden er afgelopen zomer in het "
         "dorp gemeld?", "https://waarneming.nl/"),
    47: ("Een kast die nooit bezet raakte? Misschien hangt hij te warm, te laag of zonder vrije "
         "aanvliegroute. Nu is het moment om hem te verhangen.", KNNV + "nestkasten-voor-de-gierzwaluw/"),
    48: ("Pakjesavond komt eraan: een gierzwaluwkast is een mooi cadeau voor iemand met een hoge, "
         "schaduwrijke gevel.", KNNV + "nestkast-voor-de-gierzwaluw-kopen-en-ophangen/"),
    49: ("Lange avonden? De KNNV heeft een lijst met boeken en artikelen over de gierzwaluw.",
         KNNV + "literatuur/"),
    50: ("Loop eens door het dorp en zoek een plek voor volgend jaar: een hoge gevel op het noorden of "
         "oosten, met vrij baan eronder.", KNNV + "nestkasten-voor-de-gierzwaluw/"),
    51: ("Kerstvakantie: bouw samen met de (klein)kinderen een kast. Een bouwtekening staat op de site "
         "van de KNNV.", KNNV + "nestkast-voor-gierzwaluw-zelf-maken-en-ophangen/"),
}
