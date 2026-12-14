"""De 53 edities, één per ISO-week. Alle getallen komen uit de bronnen in bronnen.py.

Velden:
  regio   sleutel uit regios.py (kaartje + plek voor het weer)
  live    lijst met blokjes: "regen", "wind", "strijen", "lokker"
  koers   voor "wind": vliegrichting in graden + naam
  titel, tekst, weetje, bron (lijst met sleutels uit bronnen.py)
  eerste  optioneel: andere titel/tekst voor de allereerste editie
"""

AFRIKA = ["regen"]
THUIS = ["strijen"]
THUIS_LOKKER = ["strijen", "lokker"]

EDITIES = {
    # ---------------------------------------------------------------- winterreis
    1: dict(regio="zo-afrika", live=AFRIKA,
            titel="Halverwege de winterreis",
            tekst="Je gierzwaluwen zitten nog in het zuidoosten van Afrika, rond Malawi en "
                  "Mozambique. Dat is niet hun eindbestemming maar een uitstapje: eind oktober "
                  "vertrokken ze uit het Congobekken, en pas eind februari gaan ze terug. Wij "
                  "zouden dat een tweede vakantie noemen.",
            weetje="De Nederlandse loggervogels bleven gemiddeld 117 dagen weg op die tocht naar "
                   "het zuidoosten. De kortste duurde 68 dagen, de langste 169.",
            bron=["klaassen2014"]),
    2: dict(regio="zo-afrika", live=AFRIKA,
            titel="Een camera in de kast",
            tekst="In Malawi regent het, in Strijen ook, en daar houdt de vergelijking op. "
                  "Jouw kasten staan leeg tot mei. Tijd genoeg voor een winterproject.",
            weetje="In Nederland wordt sinds 2003 met kleine infraroodcamera's in bezette "
                   "nestkasten vastgelegd wanneer het eerste ei valt, wanneer de jongen uit het ei "
                   "komen en wanneer ze vertrekken, onder meer via Gierzwaluwbescherming "
                   "Nederland. Wie zijn hond met Meshtastic volgt, krijgt een camera in een kast "
                   "ook wel aan de praat.",
            bron=["camera"]),
    3: dict(regio="zo-afrika", live=AFRIKA,
            titel="Twee jaar zonder landen",
            tekst="De jongen die afgelopen zomer vertrokken, zitten nu ook ergens boven Afrika. "
                  "Ze hebben in hun leven precies één nest van binnen gezien, en dat blijft "
                  "voorlopig zo.",
            weetje="Een jonge gierzwaluw blijft na het uitvliegen zo'n twee à drie jaar in de "
                   "lucht, tot hij geslachtsrijp is en zelf een nestplek gaat zoeken.",
            bron=["vv_jong"]),
    4: dict(regio="zo-afrika", live=AFRIKA,
            titel="De eersten keren om",
            tekst="Eind januari beginnen de eerste vogels aan de terugweg naar het Congobekken. "
                  "Geen haast: Strijen is pas in mei aan de beurt.",
            weetje="De vroegste Nederlandse loggervogel was op 25 januari terug in het "
                   "Congobekken, de laatste pas op 16 maart. Een vogel uit Noordhorn deed het op "
                   "2 februari.",
            bron=["klaassen2014"]),
    5: dict(regio="zo-afrika", live=AFRIKA,
            titel="Familie van de kolibrie",
            tekst="Voor de verjaardagsquiz: een gierzwaluw is geen zwaluw. Hij lijkt er alleen op, "
                  "zoals een dolfijn op een vis.",
            weetje="Gierzwaluwen horen bij de orde Apodiformes, samen met de kolibries. Boeren- en "
                   "huiszwaluwen zijn zangvogels en dus maar verre familie.",
            bron=["wiki"]),
    6: dict(regio="zo-afrika", live=AFRIKA,
            titel="Pootloos",
            tekst="Linnaeus gaf ze in 1758 een wetenschappelijke naam, en daar zit een belediging "
                  "in die ze niet verdienen.",
            weetje="Apus komt van het Griekse apous: zonder poten. Ze hebben er wel, maar die zijn "
                   "zo klein dat ze vooral dienen om zich ergens aan vast te klampen, niet om mee "
                   "te lopen.",
            bron=["wiki"]),
    7: dict(regio="zo-afrika", live=AFRIKA,
            titel="Terug naar Congo",
            tekst="Deze weken trekken ze van het zuidoosten terug naar het Congobekken, het "
                  "vertrekpunt voor de reis naar het noorden. Ze komen dus alweer dichterbij, al "
                  "merk je daar in Strijen nog niks van.",
            weetje="Gemiddeld waren de Nederlandse loggervogels op 23 februari terug in het "
                   "Congobekken.",
            bron=["klaassen2014"]),
    # ---------------------------------------------------------------- Congo, voorjaar
    8: dict(regio="congo", live=AFRIKA,
            titel="Tien maanden",
            tekst="Je weet het vast al, maar het blijft absurd: de vogels die nu boven Congo "
                  "hangen, hebben sinds ze in juli bij jou wegvlogen waarschijnlijk geen grond "
                  "meer gevoeld.",
            weetje="Zweeds onderzoek met loggers liet zien dat gierzwaluwen buiten het "
                   "broedseizoen tot tien maanden achter elkaar in de lucht blijven. Sommige "
                   "landden af en toe een nacht, andere helemaal nooit.",
            bron=["hedenstrom2016"]),
    9: dict(regio="congo", live=AFRIKA,
            titel="Groesbeek, Noordhorn, Noordwijk",
            tekst="Bijna alles wat deze krant over de route weet, komt van een handvol Nederlandse "
                  "vogels. Die verdienen een vermelding.",
            weetje="In 2010 en 2011 kregen gierzwaluwen in Groesbeek, Noordhorn en Noordwijk een "
                   "logger van 0,7 tot 1 gram op hun rug. Twaalf vogels leverden samen zestien "
                   "complete jaarrondes op.",
            bron=["klaassen2014"]),
    10: dict(regio="congo", live=AFRIKA,
             titel="Zelfde route, eerder op pad",
             tekst="Zitten Hollandse gierzwaluwen in Afrika in een eigen hoekje? Nee, ze delen de "
                   "route met de rest van Noord-Europa. Ze zijn alleen vroeger.",
             weetje="Nederlandse en Zweedse gierzwaluwen volgen ongeveer dezelfde route, maar de "
                    "Nederlandse vertrekken en komen zo'n twee weken eerder aan.",
             bron=["klaassen2014"]),
    11: dict(regio="congo", live=AFRIKA,
             titel="Toch weleens een boom",
             tekst="Tien maanden in de lucht is de regel. Maar elke regel heeft een uitzondering, "
                   "en die zit meestal in het weer.",
             weetje="In Zweden zijn gierzwaluwen gezien die bij slecht weer de nacht in een boom "
                    "doorbrachten. Het onderzoek naar hun trek noemt het ook: af en toe een "
                    "overnachting in de bomen.",
             bron=["boom", "akesson2012"]),
    12: dict(regio="congo", live=AFRIKA,
             titel="Slapen op hoogte",
             tekst="Slapen doen ze niet op een tak maar in de lucht. Een bed is maar ballast.",
             weetje="Gierzwaluwen die niet broeden, brengen de nacht vliegend door. Alleen in het "
                    "broedseizoen zitten ze 's nachts op het nest.",
             bron=["akesson2012"]),
    13: dict(regio="congo", live=AFRIKA,
             titel="Koffers pakken",
             tekst="Eind maart vertrekken de eerste vogels uit het Congobekken. Niet meteen naar "
                   "het noorden, maar eerst een flink eind naar het westen.",
             weetje="De vroegste Nederlandse loggervogel vertrok op 29 maart uit het Congobekken. "
                    "Gemiddeld was het 8 april, en de laatste ging op 24 april.",
             bron=["klaassen2014"]),
    # ---------------------------------------------------------------- terugreis
    14: dict(regio="golf", live=["wind"], koers=(290, "westnoordwesten"),
             titel="Recht over de Golf van Guinee",
             tekst="Deze weken steken ze over: van het Congobekken in een vrijwel rechte lijn naar "
                   "Liberia, dwars over de Golf van Guinee. Geen kust volgen, gewoon over zee.",
             weetje="Alle Nederlandse loggervogels kozen in het voorjaar die rechte lijn over zee, "
                    "richting westnoordwest.",
             bron=["klaassen2014"]),
    15: dict(regio="liberia", live=AFRIKA,
             titel="Tankstation Liberia",
             tekst="Liberia is het tankstation van de terugreis. Alle gevolgde vogels stopten er, "
                   "sommige wekenlang.",
             weetje="Een vogel uit Noordhorn bleef twintig dagen in Liberia, stopte daarna nog vier "
                    "dagen in Marokko en was op 7 mei thuis.",
             bron=["klaassen2014"]),
    16: dict(regio="liberia", live=AFRIKA,
             titel="Eten onder het vliegen",
             tekst="De meeste trekvogels vliegen een stuk, stoppen lang om op te vetten en vliegen "
                   "dan weer verder. Gierzwaluwen doen dat anders: die eten onderweg gewoon door.",
             weetje="Een gemiddelde trekvogel heeft voor elke vliegdag zo'n zeven dagen bijtanken "
                    "nodig. Bij gierzwaluwen is dat ongeveer één op één, omdat ze tijdens het "
                    "trekken al vliegend blijven eten.",
             bron=["klaassen2014", "akesson2012"]),
    17: dict(regio="marokko", live=["wind"], koers=(20, "noordnoordoosten"),
             titel="782 kilometer per dag",
             tekst="Na Liberia gaat het hard: noordnoordoost, over de Sahara, en bij de meeste "
                   "vogels nog een korte stop in Marokko.",
             weetje="Op vliegdagen haalden de Nederlandse vogels in het voorjaar gemiddeld 782 "
                    "kilometer per dag, de snelste ruim 1.200. Elf van de zestien trajecten hadden "
                    "na de Sahara nog een stop in Noordwest-Afrika.",
             bron=["klaassen2014"]),
    18: dict(regio="spanje", live=["wind"], koers=(20, "noordnoordoosten"),
             titel="Bijna",
             tekst="Ze zitten nu ergens tussen Marokko en Frankrijk. De vroegste gevolgde vogel "
                   "was op 3 mei thuis. Wordt het in Zuid-Europa koud en nat, dan loopt het "
                   "vertraging op.",
             weetje="In 2018 kwamen veel gierzwaluwen laat aan: in Zuid-Europa was het zo slecht "
                    "weer geweest dat men zich zorgen maakte.",
             bron=["klaassen2014", "fitis2018"]),
    # ---------------------------------------------------------------- broedseizoen
    19: dict(regio="strijen", live=THUIS,
             titel="Welkom thuis",
             tekst="Deze week is het zover, of het is al gebeurd: gemiddeld komen ze rond 8 mei "
                   "aan. Jij weet beter dan deze krant wanneer de eerste boven de stal gierde. "
                   "Antwoord op deze mail, dan weet Koen het ook.",
             weetje="De terugreis van het Congobekken naar Nederland duurde gemiddeld 30 dagen en "
                    "8.852 kilometer. Daarvan waren er maar twaalf vliegdagen.",
             bron=["klaassen2014"]),
    20: dict(regio="strijen", live=THUIS,
             titel="Eerst de kast terugveroveren",
             tekst="Wie terugkomt, wil zijn oude plek terug. Dat gaat niet altijd netjes.",
             weetje="Op camerabeelden uit een nestkast duurde een gevecht om de nestplaats ruim "
                    "twee uur. De vogels grijpen elkaar vast tot er één het opgeeft.",
             bron=["gevecht"]),
    21: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Eieren",
             tekst="In de bezette kasten vallen de eerste eieren. Twee of drie, meer niet. "
                   "Gierzwaluwen gaan voor kwaliteit.",
             weetje="Eieren worden gelegd van begin mei tot begin juli, met een piek in de tweede "
                    "helft van mei en de eerste helft van juni. Er is één legsel per jaar.",
             bron=["bergeijk"]),
    22: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Lokker aan",
             tekst="Het lokkerseizoen is begonnen. Er vliegen nu ook vogels rond die nog geen "
                   "plek hebben, en voor die vogels helpt een beetje reclame.",
             weetje="Het advies: speel het geluid zo dicht mogelijk bij de ingang af, 's ochtends "
                    "tot 13 uur en 's avonds van 18 uur tot zonsondergang, van eind mei tot eind "
                    "juli. Zodra een kast bezet is, stop je.",
             bron=["fiche"]),
    23: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Drie weken broeden",
             tekst="Er wordt gebroed. Saai voor de camera, cruciaal voor de vogel.",
             weetje="De broedduur is 18 tot 22 dagen. Iemand met een camera in de kast telde bij "
                    "zijn paar precies 21 dagen.",
             bron=["fiche", "fitis2018"]),
    24: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Week één: blind en kaal",
             tekst="In de eerste kasten zijn de jongen uit het ei. De eerste week zijn ze blind en "
                   "kaal, en ze groeien hard.",
             weetje="Een nestkastdagboek telde de eerste drie dagen 15 tot 20 voerbeurten per dag. "
                    "Na vijf dagen waren de jongen al zo'n zes centimeter lang.",
             bron=["fitis2018"]),
    25: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Volhouden loont",
             tekst="Hangt er een kast nog leeg terwijl de lokker al weken speelt? Dat is normaal. "
                   "Gierzwaluwen kiezen langzaam en onthouden goed.",
             weetje="In Fitis beschreef een liefhebber hoe het afspelen van gierzwaluwgeluiden na "
                    "lang proberen eindelijk een broedpaar opleverde.",
             bron=["fitis2023"]),
    26: dict(regio="strijen", live=THUIS_LOKKER,
             titel="De voedselbal",
             tekst="Een gierzwaluw komt niet voor één vliegje terug naar het nest. Hij komt pas "
                   "als het de moeite waard is.",
             weetje="De ouders plakken honderden insecten met speeksel aan elkaar tot een "
                    "voedselbal. Een flink jong krijgt er zo'n twintig per dag.",
             bron=["voedselbal"]),
    27: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Slecht weer? Spaarstand.",
             tekst="Op koude, natte dagen vliegen er weinig insecten. De ouders blijven dan soms "
                   "dagen weg om ergens anders eten te zoeken.",
             weetje="De jongen overbruggen dat: ze laten hun lichaamstemperatuur zakken en "
                    "verbruiken zo weinig energie dat ze dagen zonder voer kunnen.",
             bron=["torpor"]),
    28: dict(regio="strijen", live=THUIS_LOKKER,
             titel="112 kilometer per uur",
             tekst="Die gierende groepjes op zomeravonden rond je kasten heten in het vak "
                   "'screaming parties'. Het is ook het snelste wat ze doen.",
             weetje="Met hogesnelheidscamera's werd bij zulke groepen gemiddeld 75 km/u gemeten, "
                    "met een record van 31,1 meter per seconde: 112 km/u, op eigen kracht.",
             bron=["henningsson2010"]),
    29: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Schemerklimmers",
             tekst="Let vanavond bij zonsondergang eens op: de gierzwaluwen boven je hoofd "
                   "verdwijnen recht omhoog.",
             weetje="Op de KNMI-weerradar is te zien dat ze in de avondschemering tot zo'n 2,5 "
                    "kilometer hoog klimmen, en bij zonsopkomst precies hetzelfde doen. "
                    "Waarschijnlijk halen ze daarboven oriëntatie, en gaat het niet alleen om "
                    "slapen.",
             bron=["dokter2013"]),
    30: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Opdrukken en wegwezen",
             tekst="De jongen doen aan bodybuilding: ze drukken zich op hun vleugels op om sterk "
                   "genoeg te worden voor de eerste vlucht. Dan zijn ze weg, en ze komen niet "
                   "terug om gedag te zeggen. Eind juli mag de lokker uit.",
             weetje="Tot wel 90 procent van de jongen vliegt 's avonds uit, tot diep in de "
                    "schemering. Daarna worden ze niet meer bij het nest gezien.",
             bron=["gier2005", "wortelboer"]),
    # ---------------------------------------------------------------- herfsttrek
    31: dict(regio="frankrijk", live=["wind"], koers=(200, "zuidzuidwesten"),
             titel="Weg",
             tekst="De volwassen vogels zijn vertrokken of staan op het punt. Het wordt stil boven "
                   "de stal. Tot mei.",
             weetje="Gemiddeld vertrokken de Nederlandse loggervogels op 23 juli, de vroegste op "
                    "13 juli en de laatste op 3 augustus.",
             bron=["klaassen2014"]),
    32: dict(regio="spanje", live=["wind"], koers=(200, "zuidzuidwesten"),
             titel="Eerst naar Spanje",
             tekst="De eerste etappe gaat naar het zuidzuidwesten, naar het Iberisch "
                   "schiereiland. Daar houden de meeste even pauze.",
             weetje="Tien van de zestien gevolgde trajecten hadden een stop in Spanje of "
                    "Portugal. Een vogel uit Noordhorn bleef er zeven dagen.",
             bron=["klaassen2014"]),
    33: dict(regio="sahara", live=["wind"], koers=(180, "zuiden"),
             titel="Een omweg van zestig procent",
             tekst="Nu de Sahara. Wie een liniaal pakt, ziet dat de route naar Congo een flinke "
                   "omweg is. Gierzwaluwen hebben geen liniaal, maar wel de wind.",
             weetje="De herfstroute van de Nederlandse vogels was gemiddeld zo'n 60 procent langer "
                    "dan de kortst mogelijke weg. Zweeds onderzoek met 72 trajecten keek hoe ze "
                    "daarbij de wind boven de woestijn gebruiken.",
             bron=["klaassen2014", "akesson2016"]),
    34: dict(regio="sahel", live=AFRIKA,
             titel="Pitstop Niger",
             tekst="Na de woestijn buigen ze af naar het oosten, door de Sahel. Daar is het nu "
                   "regentijd, en dus is er eten.",
             weetje="Dertien van de zestien trajecten hadden een stop ten zuiden van de Sahel, "
                    "vaak in Niger. Een vogel uit Noordhorn bleef er 21 dagen.",
             bron=["klaassen2014"]),
    35: dict(regio="sahel", live=AFRIKA,
             titel="Vijfenveertig dagen",
             tekst="Van Strijen naar Congo is geen weekje vliegen, maar ruim zes weken reizen.",
             weetje="De herfsttrek duurde gemiddeld 45 dagen en 8.914 kilometer: 22 vliegdagen en "
                    "23 pauzedagen. Op vliegdagen legden ze 420 kilometer per dag af.",
             bron=["klaassen2014"]),
    # ---------------------------------------------------------------- Congo, najaar
    36: dict(regio="congo", live=AFRIKA,
             titel="Aangekomen",
             tekst="Rond deze tijd bereiken de meeste het Congobekken: het grootste regenwoud van "
                   "Afrika, en voor een paar maanden hun adres.",
             weetje="Gemiddeld kwamen de Nederlandse vogels op 6 september in het Congobekken "
                    "aan. De vroegste was er al op 8 augustus, de laatste pas op 14 oktober.",
             bron=["klaassen2014"]),
    37: dict(regio="congo", live=AFRIKA,
             titel="Regen is eten",
             tekst="Waarom juist hier? Om dezelfde reden als altijd: eten. In de tropen vliegen "
                   "na een bui massaal insecten uit, zoals zwermende termieten.",
             weetje="Al in 1972 beschreef een onderzoeker dat gierzwaluwen in Afrika steeds weer "
                    "opduiken waar het regent.",
             bron=["klaassen2014"]),
    38: dict(regio="congo", live=AFRIKA,
             titel="214 dagen Afrika",
             tekst="Het Congobekken is een basiskamp, geen eindbestemming. Ze zitten er, ze gaan "
                   "weg, ze komen terug.",
             weetje="De Nederlandse vogels brachten in totaal gemiddeld 97 dagen door in het "
                    "Congobekken. Hun hele winter in Afrika duurde gemiddeld 214 dagen.",
             bron=["klaassen2014"]),
    39: dict(regio="congo", live=AFRIKA,
             titel="Weervlucht",
             tekst="Weet je nog, die koude, natte dagen afgelopen zomer? Voor een gierzwaluw "
                   "zonder nest is dat geen kleinigheid.",
             weetje="Bij slecht weer kost vliegen meer energie dan het oplevert, want er zijn dan "
                    "nauwelijks insecten. Vogels zonder nestplaats wijken dan uit naar streken met "
                    "beter weer.",
             bron=["weervlucht"]),
    40: dict(regio="congo", live=AFRIKA,
             titel="Op de grens van kunnen",
             tekst="In die gierende zomergroepjes zitten ze letterlijk op hun maximum. Dat is "
                   "gemeten.",
             weetje="Tijdens die snelle groepsvluchten klommen ze gemiddeld 4 meter per seconde. "
                    "Wie sneller vooruit vloog, klom minder snel: een teken dat ze op hun "
                    "maximum zaten.",
             bron=["henningsson2010"]),
    41: dict(regio="congo", live=AFRIKA,
             titel="Wie zit er nog meer?",
             tekst="Of gierzwaluwen uit heel Europa in Afrika door elkaar zitten, of dat elk land "
                   "een eigen hoekje heeft, was lang een open vraag.",
             weetje="Met ringen kwam je daar niet achter: ringterugmeldingen uit Afrika geven "
                    "weinig houvast. Pas loggers lieten zien dat Nederlandse en Zweedse vogels in "
                    "hetzelfde gebied overwinteren.",
             bron=["klaassen2014", "akesson2012"]),
    42: dict(regio="congo", live=AFRIKA,
             titel="De eersten gaan alweer",
             tekst="Half oktober vertrekken de eerste vogels uit Congo naar het zuidoosten. "
                   "Stilzitten is niet hun ding.",
             weetje="Een gevolgde vogel uit Noordhorn vertrok op 13 oktober en kwam pas op "
                    "2 februari terug in het Congobekken.",
             bron=["klaassen2014"]),
    43: dict(regio="congo", live=AFRIKA,
             titel="Op naar Malawi",
             tekst="Eind oktober vertrekt het gros naar het zuidoosten van Afrika.",
             weetje="Gemiddeld verlieten de Nederlandse vogels het Congobekken rond 30 oktober, "
                    "de vroegste al op 27 september. Bestemming: vooral Malawi en Mozambique.",
             bron=["klaassen2014"]),
    # ---------------------------------------------------------------- winterreis
    44: dict(regio="zo-afrika", live=AFRIKA,
             titel="Achter de regen aan",
             tekst="In het zuidoosten van Afrika begint rond deze tijd het regenseizoen. Dat ze "
                   "daar nu naartoe gaan, is waarschijnlijk geen toeval.",
             weetje="Een gierzwaluw met een lichtlogger trok in de winter mee met de zomerregens "
                    "daar, en was eind januari terug in het Congobekken.",
             bron=["uct"]),
    45: dict(regio="zo-afrika", live=AFRIKA,
             titel="Luchtplankton",
             tekst="Wat eten ze daar eigenlijk? Alles wat klein is en vliegt of zweeft.",
             weetje="Hun menu heet luchtplankton: vliegjes, muggen, bladluizen en zelfs kleine "
                    "spinnetjes die met opstijgende warme lucht meewaaien.",
             bron=["plankton", "boom"]),
    46: dict(regio="zo-afrika", live=AFRIKA,
             titel="288.000 kilometer",
             tekst="Even rekenen bij de koffie.",
             weetje="Een gierzwaluw vliegt naar schatting zo'n 288.000 kilometer per jaar. Dat is "
                    "ruim zeven keer om de aarde.",
             bron=["vv_afrika"]),
    47: dict(regio="zo-afrika", live=AFRIKA,
             titel="21 jaar",
             tekst="Hoe oud wordt zo'n vogel? Ouder dan je denkt.",
             weetje="De oudste bekende gierzwaluw kwam uit Zwitserland en werd 21 jaar. Met "
                    "288.000 kilometer per jaar is dat ruwweg zes miljoen kilometer: bijna acht "
                    "keer naar de maan en terug.",
             bron=["oudste", "vv_afrika"]),
    48: dict(regio="zo-afrika", live=AFRIKA,
             titel="Het nest",
             tekst="Een gierzwaluwnest is geen bouwwerk. Het is een slordig hoopje met een kuiltje "
                   "erin.",
             weetje="Het nest is een rommelig kommetje van hooi, veertjes, haren en zaadpluis, aan "
                    "elkaar geplakt met speeksel. Modder gebruiken ze niet; dat doet de "
                    "huiszwaluw.",
             bron=["fiche"]),
    49: dict(regio="zo-afrika", live=AFRIKA,
             titel="Dubbelganger",
             tekst="In Malawi vliegen in deze tijd allerlei soorten gierzwaluwen door elkaar. Een "
                   "donkere gierzwaluw hoog in de lucht is daar dus niet vanzelf een van onze "
                   "gierzwaluwen: er vliegen soorten die er bijna precies hetzelfde uitzien.",
             weetje="Waarnemingen in Afrika zijn lastig, omdat de gierzwaluw daar makkelijk te "
                    "verwarren is met de Kaapse gierzwaluw (Apus barbatus).",
             bron=["klaassen2014"]),
    50: dict(regio="zo-afrika", live=AFRIKA,
             titel="Navigeren zonder gps: hoe een lichtmetertje van 0,7 gram hun route verraadde",
             tekst="Dat we zo zeker weten dat je gierzwaluwen nu rond Malawi zitten, is nog niet "
                   "zo lang zo. Van de bijna 23.000 gierzwaluwen die tussen 1911 en 2011 in "
                   "Nederland een ring kregen, werden er maar vier ooit teruggemeld ten zuiden van de "
                   "Sahara: één in de Centraal-Afrikaanse Republiek, één in Congo en twee in Malawi. "
                   "Waar ze de winter doorbrachten, was grotendeels giswerk.\n\n"
                   "En dat is meer dan nieuwsgierigheid. In Engeland nam het aantal gierzwaluwen "
                   "tussen 1994 en 2011 met 39 procent af, in Denemarken sinds 1980 met een derde. "
                   "Meestal krijgt het verdwijnen van nestplekken de schuld, maar wie wil weten of het "
                   "ook onderweg of in Afrika misgaat, moet eerst weten waar ze dan zitten. Daarom "
                   "kregen in 2010 twaalf gierzwaluwen uit Groesbeek, Noordhorn en Noordwijk een "
                   "rugzakje mee. Een jaar later werden er negen teruggevangen.",
             weetje="Dat rugzakje is een geolocator: 0,7 gram, op een vogel van ongeveer 40 gram, "
                    "vastgemaakt met een harnasje van dun polyesterdraad. Er zit geen gps in en geen "
                    "zender, alleen een lichtsensor, een klok en geheugen. Een jaar lang houdt hij bij "
                    "hoe licht het is. Uit die lichtcurve lees je per dag af wanneer de zon opkwam en "
                    "onderging, en daaruit volgt de plek.\n\n"
                    "De lengte van de dag geeft de breedtegraad. Op 21 december duurt de dag in "
                    "Strijen 7 uur en 47 minuten, rond Malawi bijna 13 uur. Het tijdstip van het "
                    "midden van de dag geeft de lengtegraad: valt het middaguur een uur eerder dan in "
                    "Greenwich, dan zit je 15 graden oostelijker. Zo bepaalden zeevaarders vroeger ook "
                    "hun positie, en ook zij liepen vast op de lengtegraad: dat lukte pas goed toen er "
                    "in de achttiende eeuw klokken kwamen die op zee gelijk bleven lopen.\n\n"
                    "Elke minuut telt. Rond Malawi scheelt een minuut fout in het middaguur zo'n 27 "
                    "kilometer, een minuut fout in de daglengte bijna 30. Een wolk voor de zon maakt de "
                    "dag schijnbaar korter, dus zit een positie er al snel een paar honderd kilometer "
                    "naast. En rond 21 maart en 23 september valt de breedtegraad helemaal niet te "
                    "berekenen: dan duurt de dag overal op aarde ongeveer even lang. Juist dan zitten "
                    "ze in het Congobekken, vlak bij de evenaar, waar de dag het hele jaar rond de "
                    "twaalf uur duurt. Lastiger kun je het een onderzoeker niet maken.\n\n"
                    "En hoe weet de gierzwaluw zelf waar hij is? Dat weet niemand precies. Vogels "
                    "gebruiken de zon, de sterren en het aardmagnetisch veld als kompas. Met de "
                    "weerradar ontdekten Nederlandse onderzoekers dat gierzwaluwen niet alleen bij "
                    "zonsondergang maar ook bij zonsopkomst tot zo'n 2,5 kilometer hoog klimmen. Hun "
                    "vermoeden: daarboven peilen ze hoe de lucht in elkaar zit en zien ze verre "
                    "herkenningspunten en het weer aan de horizon. Een ochtend- en avondcontrole van "
                    "de navigatie, zeg maar.",
             bron=["klaassen2014", "akesson2012", "dokter2013"]),
    51: dict(regio="zo-afrika", live=AFRIKA,
             titel="Waarom geen live stip?",
             tekst="Eerlijk is eerlijk: niemand weet waar jouw gierzwaluwen nu precies zitten. "
                   "Deze krant laat zien waar ze gemiddeld zitten, op basis van vogels die een "
                   "logger droegen. Het weer van die plek is wel echt van deze week.",
             weetje="Een lichtlogger is geen zender. Hij meet een jaar lang elke minuut het licht "
                    "en bewaart dat. Pas als de vogel een jaar later bij zijn kolonie wordt "
                    "teruggevangen, kun je de route uitlezen.",
             bron=["uct"]),
    52: dict(regio="zo-afrika", live=AFRIKA,
             titel="Kerst in de regentijd: waarom je gierzwaluwen nu juist rond Malawi zitten",
             tekst="De stip staat zo ver van Strijen als hij het hele jaar komt: in het zuidoosten "
                   "van Afrika, bijna 8.000 kilometer hemelsbreed van de stal. Dat is opvallend, "
                   "want in september waren ze al in het Congobekken, het grote regenwoud rond de "
                   "evenaar. Waarom daar niet gewoon blijven?\n\n"
                   "Toch deden alle Nederlandse vogels met een logger het: tussen eind oktober en "
                   "eind februari maakten ze een uitstap naar het zuidoosten, vooral naar Malawi en "
                   "Mozambique. En dat valt samen met de regentijd daar: in Mozambique valt de meeste "
                   "regen van oktober tot maart.",
             weetje="Al in 1972 schreef de Britse vogelkenner Reginald Moreau dat gierzwaluwen "
                    "'s winters zo'n beetje overal ten zuiden van de Sahara opduiken, en dat ze steeds "
                    "weer samen met de regen komen. De loggers bevestigen dat: de Nederlandse vogels "
                    "lijken de regen te volgen.\n\n"
                    "De verklaring zit waarschijnlijk in het menu. Een gierzwaluw eet wat er door de "
                    "lucht zweeft, en na een flinke bui zit de lucht vol: vliegende mieren en "
                    "termieten komen massaal uit de grond, muggen uit het water, en de opstijgende "
                    "lucht van een onweersbui tilt dat de hoogte in, precies waar een gierzwaluw "
                    "jaagt.\n\n"
                    "Ook de omweg op de trek past in dat plaatje. Nederlandse en Zweedse "
                    "gierzwaluwen nemen niet de kortste weg naar het Congobekken, maar maken in najaar "
                    "en voorjaar een bocht door tropisch West-Afrika. Gemiddeld vlogen de Nederlandse "
                    "vogels in het najaar 8.914 kilometer van de kast naar het Congobekken, en in het "
                    "voorjaar 8.852 kilometer terug.",
             bron=["klaassen2014", "akesson2012"]),
    53: dict(regio="zo-afrika", live=AFRIKA,
             titel="Het jaar in vier datums",
             tekst="Het vuurwerk van oud en nieuw missen ze, bijna 8.000 kilometer "
                   "verderop. Voor in de agenda, de gemiddelden van de Nederlandse loggervogels: "
                   "rond 23 februari terug in Congo, rond 8 april vertrek naar het noorden, rond "
                   "8 mei boven Strijen en rond 23 juli weer weg.",
             weetje="Het zijn gemiddelden van een handvol vogels. Jouw eerste kan er zomaar een "
                    "week naast zitten. Dat is geen fout, dat is biologie.",
             bron=["klaassen2014"]),
}

# De allereerste editie (zondag 27 december 2026) krijgt deze tekst, wat de week ook is.
EERSTE = dict(
    titel="Welkom bij Pete's Gierpost: kerst op 8.000 kilometer van de stal",
    tekst="Vanaf vandaag krijg je elke zondag om negen uur bericht over waar je gierzwaluwen "
          "ongeveer zitten. Nu, met kerst, zijn ze verder van Strijen dan op enig ander moment van "
          "het jaar: rond Malawi en Mozambique, hemelsbreed zo'n 7.900 kilometer van de stal. Daar is "
          "het zomer en regentijd, en voor een vogel die van vliegende insecten leeft is dat precies "
          "goed: na een bui zit de lucht vol eten.\n\n"
          "Elke week schuift de stip op het kaartje een stukje op, met het weer van die plek, een "
          "foto, een weetje en een tip voor thuis. Voor in de agenda, de gemiddelden van de "
          "Nederlandse vogels die een logger droegen: rond 23 februari terug in het Congobekken, rond "
          "8 april vertrek naar het noorden, rond 8 mei boven Strijen en rond 23 juli weer weg.",
    weetje="Een gierzwaluw die met kerst boven Malawi vliegt, is daar niet ergens gaan zitten. "
           "Zweedse onderzoekers gaven gierzwaluwen een minuscule logger mee die niet alleen licht "
           "meet, maar ook beweging. In de tien maanden tussen vertrek uit het broedgebied en "
           "terugkeer bleken ze meer dan 99 procent van de tijd in de lucht te zijn. Sommige vogels "
           "zijn in die tien maanden geen enkele keer geland; de meeste zaten heel af en toe even "
           "stil. Eten, drinken, slapen: alles gaat vliegend. Een slaapplek van gierzwaluwen is in "
           "Afrika ten zuiden van de Sahara dan ook nog nooit gevonden.\n\n"
           "En voor jouw kasten: Nederlandse nestkastcamera's lieten over 376 broedsels zien dat de "
           "eerste ouder rond 3 mei terug is, het eerste ei rond 19 mei valt, het eerste jong rond "
           "10 juni uit het ei komt en de laatste jongen rond 22 juli uitvliegen. De jonkies die "
           "afgelopen juni in jouw kast zaten, zaten dus netjes op schema.",
    bron=["hedenstrom2016", "camera", "klaassen2014"],
)

assert sorted(EDITIES) == list(range(1, 54)), "er moet voor elke ISO-week (1-53) een editie zijn"
