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
            titel="Kettingtrek: waarom Spaanse gierzwaluwen verder naar het zuiden overwinteren dan de jouwe",
            tekst="Je gierzwaluwen zitten nog in het zuidoosten van Afrika, rond Malawi en "
                  "Mozambique. Dat is geen eindbestemming maar een lange uitstap: eind oktober "
                  "vertrokken ze uit het Congobekken, en pas eind februari zijn ze daar terug. De "
                  "Nederlandse loggervogels bleven gemiddeld 117 dagen weg op die tocht, de kortste "
                  "68 dagen, de langste 169.\n\n"
                  "Zitten alle Europese gierzwaluwen hier? Nee. En dat doet ertoe: als je weet welke "
                  "vogels waar overwinteren, weet je ook welke broedvogels in Europa het merken als "
                  "het in één deel van Afrika misgaat. Een groot Zweeds onderzoek zette daarom de "
                  "routes van gierzwaluwen uit heel Europa naast elkaar, en vond iets wat bij "
                  "trekvogels zelden voorkomt.",
            weetje="Bij de meeste trekvogels geldt haasje-over, in het vak 'leapfrog migration': de "
                   "noordelijkste broedvogels vliegen over de rest heen en overwinteren het verst naar "
                   "het zuiden. Gierzwaluwen doen het omgekeerd, met een kettingtrek: de "
                   "zuidelijkste broedvogels van Europa overwinteren het zuidelijkst in Afrika, de "
                   "noordelijke het noordelijkst. Ze schuiven als het ware in een rij op.\n\n"
                   "In Afrika verzamelen ze zich in drie grote gebieden, en populaties die in Europa "
                   "dicht bij elkaar broeden, overlappen daar flink. De zuidelijke vogels waren "
                   "groter, brachten meer jongen groot en kwamen eerder aan in hun wintergebied, in "
                   "streken waar het groen sterk met de seizoenen meegaat. Dat groen meten "
                   "onderzoekers met satellietbeelden van de vegetatie.\n\n"
                   "De verklaring van de onderzoekers: wie het eerst komt, wie het eerst maalt. "
                   "Zuidelijke vogels zijn eerder klaar met broeden, komen eerder in Afrika aan en "
                   "bezetten daar de plekken; in de broedgebieden winnen grotere vogels bovendien de "
                   "concurrentie. Dat er ook binnen Afrika veel geschoven wordt, zag een studie naar "
                   "Noord-Europese gierzwaluwen: sommige trokken in de loop van de winter steeds "
                   "verder naar het oosten, terwijl andere de hele winter in West-Afrika bleven.",
            bron=["klaassen2014", "akesson2020", "jacobsen2017"]),
    2: dict(regio="zo-afrika", live=AFRIKA,
            titel="Een winterproject: wat camera's in 376 nestkasten over gierzwaluwen verklapten",
            tekst="In Malawi regent het, in Strijen ook, en daar houdt de vergelijking op. Jouw kasten "
                  "staan leeg tot mei: tijd voor een winterproject. Een camera in een kast is niet "
                  "alleen leuk om naar te kijken, het is ook wetenschap. Veel van wat we over het "
                  "broeden van gierzwaluwen in Nederland weten, komt van liefhebbers met een camera "
                  "in de kast.\n\n"
                  "Sinds 2003 leggen zij met kleine infraroodcamera's in bezette kasten de "
                  "belangrijkste momenten vast: wanneer de ouders terug zijn, wanneer het eerste ei "
                  "valt, wanneer de jongen uitkomen en wanneer ze vertrekken. Wie zijn hond met "
                  "Meshtastic volgt, krijgt een camera in een kast ook wel aan de praat.",
            weetje="Een analyse van 376 broedsels uit de jaren 2003 tot en met 2012 laat zien hoe een "
                   "gemiddeld Nederlands gierzwaluwjaar eruitziet. De eerste ouder is rond 3 mei terug "
                   "in de kast, het eerste ei valt rond 19 mei, het eerste jong komt rond 10 juni uit, "
                   "de laatste jongen vliegen rond 22 juli uit en rond 28 juli vertrekt de laatste "
                   "ouder. Dat zijn medianen: de helft van de kasten zit eerder, de helft later.\n\n"
                   "Ook het succes is te tellen. Gemiddeld lagen er 2,5 eieren in een nest, kwamen er "
                   "2,4 uit en vlogen er 2,2 jongen uit. Bijna negen van de tien eieren leveren dus "
                   "een vliegende gierzwaluw op. Dat past bij hun strategie: weinig jongen, goed "
                   "verzorgd in een veilige holte, en een lang leven om dat vele jaren te "
                   "herhalen.\n\n"
                   "Sensoren in de kast leveren ook verrassingen op. In Duitsland hingen onderzoekers "
                   "temperatuursensoren in tot vijftig bewoonde nesten per seizoen en verzamelden zo "
                   "bijna 17.000 metingen. Daarin zagen ze 423 keer 's nachts de nesttemperatuur flink "
                   "dalen, gemiddeld 8,6 graden: het hele gezin was in een soort spaarstand gegaan. "
                   "Daarover in de zomer meer.",
            bron=["camera", "wellbrock2022"]),
    3: dict(regio="zo-afrika", live=AFRIKA,
            titel="De pubers van de lucht: wat jonge gierzwaluwen doen tot ze zelf gaan broeden",
            tekst="De jongen die afgelopen zomer uit Nederlandse kasten vertrokken, zitten nu ook "
                  "ergens boven Afrika. Ze hebben in hun leven precies één nest van binnen gezien, en "
                  "dat blijft voorlopig zo: een jonge gierzwaluw blijft na het uitvliegen zo'n twee à "
                  "drie jaar in de lucht, tot hij geslachtsrijp is en zelf een nestplek gaat "
                  "zoeken.\n\n"
                  "Die jaren zijn de gevaarlijkste van hun leven. Britse onderzoekers zochten uit "
                  "waarom de gierzwaluw daar zo hard achteruitgaat: 57 procent minder tussen 1995 en "
                  "2017. Volwassen vogels bleken net zo goed te overleven als vroeger. Wat wel daalde, "
                  "was de overleving in het eerste levensjaar, deels door nattere zomers. Het lot "
                  "van de soort hangt dus voor een groot deel aan deze jonge zwervers.",
            weetje="Een deel van de jonge vogels komt in het tweede levensjaar wel even kijken, maar "
                   "later dan de broedvogels. Onvolwassen gierzwaluwen komen in juni, de jongen van "
                   "het jaar ervoor pas eind juni of begin juli, en ze blijven hooguit een maand.\n\n"
                   "In een Nederlands dorp vingen onderzoekers van mei tot en met juli 352 van zulke "
                   "tweedejaars vogels, om hun rui te bekijken. Rui is lastig voor een vogel die nooit "
                   "landt: elke slagpen die uitvalt, maakt een gat in de vleugel. De tweedejaars "
                   "ruiden vrijwel alleen in juli, en voorzichtig: alleen de binnenste vier "
                   "handpennen, en 62 procent van de ruiende vogels verving er maar één, de binnenste. "
                   "Bij 63 procent was de rui bovendien scheef: links anders dan rechts.\n\n"
                   "In Italië begon een kwart van 590 onvolwassen gierzwaluwen al in Europa met de "
                   "rui, meestal in de tweede helft van juni. En van 27 gevolgde broedvogels begonnen "
                   "er 15 in juli, terwijl ze nog jongen voerden. Vóór vertrek kwamen ze niet verder "
                   "dan de binnenste twee handpennen; de rest volgt in Afrika.",
            bron=["vv_jong", "finch2023", "jukema2015", "boano2022", "wiki_nl"]),
    4: dict(regio="zo-afrika", live=AFRIKA,
            titel="Elk jaar dezelfde route: gierzwaluwen zijn gewoontedieren, maar elk op hun eigen manier",
            tekst="Eind januari beginnen de eerste vogels aan de terugweg naar het Congobekken. Geen "
                  "haast: Strijen is pas in mei aan de beurt. De vroegste Nederlandse loggervogel was "
                  "op 25 januari terug in het Congobekken, de laatste pas op 16 maart. Een spreiding "
                  "van zeven weken, voor vogels uit hetzelfde land.\n\n"
                  "Is dat toeval, of heeft elke gierzwaluw zijn eigen schema? Dat is meer dan een "
                  "academische vraag. Als elke vogel elk jaar naar zijn eigen vaste plek in Afrika "
                  "gaat, dan treft het verdwijnen van zo'n plek steeds dezelfde vogels, jaar na jaar.",
            weetje="Een Duitse onderzoeksgroep gaf gierzwaluwen uit één kolonie meerdere jaren achter "
                   "elkaar een logger, zodat ze dezelfde vogel twee keer of vaker konden volgen. "
                   "Uitkomst: elke vogel gebruikte jaar na jaar zijn eigen route en zijn eigen "
                   "wintergebied, en vertrok ook steeds op ongeveer hetzelfde moment. Maar vogels uit "
                   "dezelfde kolonie deden het onderling heel verschillend. Er zijn in Afrika dus "
                   "meerdere geschikte wintergebieden, en elke gierzwaluw heeft er zijn eigen "
                   "stappenplan doorheen.\n\n"
                   "Dat past bij een studie naar Noord-Europese gierzwaluwen: sommige trokken in de "
                   "loop van de winter stap voor stap verder naar het oosten en in het voorjaar via "
                   "West-Afrika terug, terwijl andere de hele winter in West-Afrika bleven.\n\n"
                   "Hoe een jonge vogel aan zijn route komt, is nog een open vraag. Jonge "
                   "gierzwaluwen trekken niet met hun ouders mee: ze vertrekken direct na het "
                   "uitvliegen, op eigen houtje. Hun eerste reis moet dus voor een groot deel "
                   "aangeboren zijn. Of ze hun route daarna met de jaren bijstellen, weet nog "
                   "niemand.",
            bron=["klaassen2014", "wellbrock2017", "jacobsen2017", "wiki_nl"]),
    5: dict(regio="zo-afrika", live=AFRIKA,
            titel="Geen zwaluw, wel familie van de kolibrie, en verrassend genoeg ook van de nachtzwaluw",
            tekst="Voor de verjaardagsquiz: een gierzwaluw is geen zwaluw. Hij lijkt er alleen op, "
                  "zoals een dolfijn op een vis. Boerenzwaluw en huiszwaluw zijn zangvogels; de "
                  "gierzwaluw hoort bij een heel andere tak van de vogelstamboom. Ze lijken op elkaar "
                  "omdat ze hetzelfde werk doen: insecten uit de lucht vangen. Daar horen lange, "
                  "smalle vleugels en een brede bek bij.\n\n"
                  "Zelfs Linnaeus trapte erin. Toen hij de soort in 1758 beschreef, noemde hij hem "
                  "Hirundo apus, en Hirundo is het geslacht van de zwaluwen. Pas in 1777 gaf de "
                  "Italiaan Scopoli de gierzwaluw een eigen geslacht: Apus.",
            weetje="Gierzwaluwen horen bij de orde Apodiformes, samen met de boomgierzwaluwen uit "
                   "Zuid-Azië en de kolibries. Er zijn zo'n 96 soorten gierzwaluwen en 368 soorten "
                   "kolibries. Wat ze delen: kleine pootjes, en lange vleugels met een kort, stevig "
                   "opperarmbeen. Bij kolibries leverde dat de perfecte vleugel om stil te hangen, "
                   "bij gierzwaluwen een vleugel om de hele dag door te vliegen.\n\n"
                   "Dan de verrassing. De Nederlandse Wikipedia meldt nog dat de gierzwaluw niet "
                   "verwant is aan de nachtzwaluw. Nieuwer onderzoek aan bouw en DNA zegt iets "
                   "anders: gierzwaluwen en kolibries zitten diep in de groep van de nachtzwaluwen en "
                   "hun verwanten. Hun naaste familie zijn de dwergnachtzwaluwen uit onder meer "
                   "Australië en Nieuw-Guinea. Die hele groep, met ook de kikkerbekken, de vetvogel "
                   "en de reuzennachtzwaluwen, heet tegenwoordig Strisores.\n\n"
                   "De twee hoofdtakken van die groep gingen waarschijnlijk zo'n 55 tot 60 miljoen "
                   "jaar geleden uit elkaar, niet lang na het uitsterven van de dinosaurussen. Uit "
                   "het vroege Eoceen zijn al gierzwaluwachtige fossielen uit Europa bekend, zoals "
                   "Primapus uit Engeland; Europa was toen vochtig en subtropisch. En een familietrek: "
                   "in deze groep komt torpor, een spaarstand van het lichaam, misschien vaker voor "
                   "dan in welke andere vogelgroep ook. Ook gierzwaluwjongen kunnen het, zoals je in "
                   "de zomer leest.",
            bron=["wiki", "wiki_apodiformes", "wiki_strisores"]),
    6: dict(regio="zo-afrika", live=AFRIKA,
            titel="Apus, de pootloze: over kale pootjes, een wapendier zonder poten en opstijgen vanaf de grond",
            tekst="De wetenschappelijke naam Apus komt van het Griekse a-pous: zonder poot. De oude "
                  "Grieken hielden de gierzwaluw voor een soort zwaluw zonder poten. Begrijpelijk: je "
                  "ziet een gierzwaluw bijna nooit zitten, en als je hem ziet, zie je vooral "
                  "vleugels.\n\n"
                  "Het idee van de pootloze vogel leeft voort in de Engelse heraldiek. Daar staat op "
                  "wapenschilden soms een 'martlet', een vogeltje zonder poten. Het werd vooral "
                  "gebruikt in de wapens van jongere zonen, misschien omdat die geen land erfden en "
                  "dus moesten rondzwerven. Of de martlet een gierzwaluw of een huiszwaluw voorstelt, "
                  "is niet zeker; meestal gaat men uit van de huiszwaluw.",
            weetje="Natuurlijk hebben gierzwaluwen wel poten, maar klein en vooral geschikt om zich "
                   "ergens aan vast te klampen. Bij de hele orde van gierzwaluwen en kolibries is de "
                   "huid van de poten bovendien kaal, zonder de hoornschubben die de meeste vogels "
                   "daar hebben.\n\n"
                   "Een hardnekkige mythe is dat een gierzwaluw op de grond niet meer kan opstijgen. "
                   "Dat klopt niet: ze kunnen vanaf een vlakke ondergrond opvliegen. Wel vertrekken ze "
                   "uit het nest het liefst met een vrije val: ze laten zich uit de opening vallen en "
                   "vliegen pas daarna echt. En naar binnen gaan ze in één rechte lijn. Daarom moet "
                   "een kast hoog hangen, met vrije ruimte eronder en ervoor.\n\n"
                   "Vind je toch eens een gierzwaluw op de grond, dan is er meestal iets mis: een "
                   "uitgeputte, zieke of te vroeg uitgevlogen vogel. Bel dan een vogelopvang.",
            bron=["wiki", "wiki_apodiformes", "fiche"]),
    7: dict(regio="zo-afrika", live=AFRIKA,
            titel="Terug naar Congo, en waarom een koude Stille Oceaan in Strijen te merken kan zijn",
            tekst="Deze weken trekken ze van het zuidoosten terug naar het Congobekken, het "
                  "vertrekpunt voor de reis naar het noorden. Gemiddeld waren de Nederlandse "
                  "loggervogels op 23 februari terug. Ze komen dus alweer dichterbij, al merk je daar "
                  "in Strijen nog niks van.\n\n"
                  "Of ze in mei ook allemaal boven de stal verschijnen, hangt voor een deel af van "
                  "hoe deze winter in Afrika verloopt. En dat blijkt weer af te hangen van wat er aan "
                  "de andere kant van de wereld gebeurt.",
            weetje="Italiaanse onderzoekers vingen jarenlang gierzwaluwen in een kolonie bij Modena en "
                   "keken wie er het jaar erop terug was. Gemiddeld overleefde meer dan 71 procent "
                   "van de volwassen vogels een jaar, vergelijkbaar met andere Europese studies. Maar "
                   "per jaar verschilde dat flink. Met loggers stelden ze vast dat hun vogels, net als "
                   "de Nederlandse, de winter in het zuidoosten van Afrika doorbrengen.\n\n"
                   "Toen ze de goede en slechte jaren naast klimaatgegevens legden, bleek niet de "
                   "regen in de Sahel en ook niet de Noord-Atlantische Oscillatie de beste "
                   "voorspeller, maar El Niño: de schommeling in de temperatuur van de Stille Oceaan "
                   "die het weer over de hele wereld beïnvloedt. In jaren met La Niña, de koude fase, "
                   "had Oost-Afrika te maken met extreem weer en afwijkende regenval, en overleefden "
                   "minder gierzwaluwen.\n\n"
                   "Bij de vale gierzwaluw, die in West-Afrika overwintert, was het anders: daar "
                   "voorspelde juist de regen in de Sahel de overleving, met de minste overlevers na "
                   "de droogste jaren. Twee soorten die in Italië naast elkaar broeden, hangen zo af "
                   "van heel ander weer in Afrika. Wie het wil volgen: het Amerikaanse weerbureau "
                   "NOAA meldt elke maand of er een El Niño of La Niña aankomt.",
            bron=["klaassen2014", "boano2020"]),
    # ---------------------------------------------------------------- Congo, voorjaar
    8: dict(regio="congo", live=AFRIKA,
            titel="Tien maanden in de lucht: hoe hou je dat vol? Door zo weinig mogelijk te klapwieken",
            tekst="De vogels die nu boven Congo hangen, hebben sinds ze in juli bij jou wegvlogen "
                  "waarschijnlijk geen grond meer gevoeld. Zweedse loggers lieten in 2016 zien dat "
                  "gierzwaluwen in de tien maanden buiten het broedseizoen meer dan 99 procent van de "
                  "tijd in de lucht zijn.\n\n"
                  "Dat roept een praktische vraag op: waar halen ze de energie vandaan? Vliegen is "
                  "duur. Een vogel die tien maanden aan één stuk vliegt, moet daar een slimme "
                  "oplossing voor hebben.",
            weetje="Een deel van het antwoord zit in de vleugel. In een windtunnel maten onderzoekers "
                   "de luchtwervelingen achter vliegende gierzwaluwen. De gierzwaluwvleugel blijkt "
                   "het efficiëntst lift te maken bij klapwieken, niet bij zweven. Logisch, schreven "
                   "ze: klapwieken is het duurste deel van het vliegen, dus daar loont zuinigheid het "
                   "meest.\n\n"
                   "Het andere deel van het antwoord is gedrag. Franse en Amerikaanse onderzoekers "
                   "filmden jagende gierzwaluwen met een draaibaar stereocamerasysteem, zodat ze elke "
                   "vlucht in drie dimensies konden reconstrueren. De vogels sloegen maar 25 procent "
                   "van de tijd met hun vleugels; 71 procent van de tijd zweefden ze. Tijdens dat "
                   "zweven kostte het versnellen, afremmen en stijgen gemiddeld 0,84 watt per kilo "
                   "lichaamsgewicht, en dat was statistisch niet van nul te onderscheiden. De energie "
                   "kwam uit de omgeving, zoals opstijgende lucht: de lucht betaalde hun vlucht.\n\n"
                   "Ook verrassend: hoewel ze jagen op piepkleine insecten die met de wind meedrijven, "
                   "pasten ze hun snelheid aan zoals een trekvogel dat doet, om zo zuinig mogelijk "
                   "afstand af te leggen. Jagen en reizen gaan bij een gierzwaluw naadloos in elkaar "
                   "over.",
            bron=["hedenstrom2016", "henningsson2014", "hedrick2018"]),
    9: dict(regio="congo", live=AFRIKA,
            titel="Wat kost een rugzakje? Over de prijs van al die mooie routekaarten",
            tekst="Bijna alles wat deze krant over de route weet, komt van vogels die een logger op "
                  "hun rug droegen: twaalf vogels uit Groesbeek, Noordhorn en Noordwijk leverden samen "
                  "zestien complete jaarrondes op. Inmiddels zijn er veel meer routes bekend, uit "
                  "onder meer Zweden, Duitsland, Italië en Spanje.\n\n"
                  "Maar een rugzakje is niet gratis. Een vogel die zijn leven lang zo zuinig mogelijk "
                  "door de lucht glijdt, voelt elke extra weerstand. Onderzoekers moeten dus een "
                  "afweging maken: wat leer je ervan, en wat kost het de vogel?",
            weetje="Een internationaal team zocht het uit met gegevens uit veertien kolonies in "
                   "Italië, Spanje, Zweden en Zwitserland. Ze vergeleken 283 gierzwaluwen en 107 vale "
                   "gierzwaluwen met een logger met 215 en 101 vogels zonder. Uitkomst: vogels met een "
                   "logger kwamen minder vaak terug. Het gewicht was het probleem niet: alle loggers "
                   "wogen minder dan 3 procent van het lichaamsgewicht, en dat gewicht had op zich "
                   "geen effect. Wel deden loggers met een uitstekend lichtsteeltje het slechter. Zo'n "
                   "steeltje moet voorkomen dat veren de lichtsensor afdekken, maar het vangt extra "
                   "wind.\n\n"
                   "Het effect verschilde sterk per plek: in Noord-Europa kwamen de loggervogels veel "
                   "beter terug dan in het zuiden. De onderzoekers adviseren loggers die zo weinig "
                   "mogelijk weerstand geven. De logger van de Nederlandse vogels, de Mk20, woog 0,7 "
                   "gram en was 3 millimeter hoog.\n\n"
                   "Intussen is de techniek verder. De loggers waarmee Zweedse onderzoekers in 2016 "
                   "die tien maanden in de lucht aantoonden, meten naast licht ook beweging. Zo zie je "
                   "niet alleen waar een vogel ongeveer is, maar ook of hij vliegt of stilzit.",
            bron=["klaassen2014", "morganti2018", "hedenstrom2016"]),
    10: dict(regio="congo", live=AFRIKA,
             titel="Nederlanders zijn eerder dan Zweden, en Britse gierzwaluwen vertrekken steeds vroeger",
             tekst="Zitten Hollandse gierzwaluwen in Afrika in een eigen hoekje? Nee, ze delen het "
                   "Congobekken en de route met de rest van Noord-Europa. Ze zijn alleen vroeger: "
                   "Nederlandse en Zweedse gierzwaluwen volgen ongeveer dezelfde route, maar de "
                   "Nederlandse vertrekken en komen zo'n twee weken eerder aan.\n\n"
                   "Dat timing ertoe doet, zie je bij andere trekvogels. Wie in een veranderend "
                   "klimaat zijn agenda niet bijstelt, kan te laat komen voor de insectenpiek of het "
                   "beste nestplekje. Daarom houden onderzoekers al decennia bij wanneer trekvogels "
                   "aankomen en vertrekken.",
             weetje="Britse onderzoekers zetten veertig jaar aan waarnemingen van vogelaars en ringers "
                    "op een rij, voor veertien algemene trekvogels. Elf van de veertien kwamen sinds "
                    "de jaren zestig duidelijk eerder aan, zes soorten zelfs meer dan tien dagen. Vier "
                    "soorten vertrokken later. Netto bleven negen soorten langer in Groot-Brittannië "
                    "dan vroeger, en juist die soorten deden het qua aantallen het best.\n\n"
                    "De gierzwaluw was de uitzondering: als enige soort vertrok hij duidelijk eerder "
                    "dan vroeger. Waarom, staat er niet bij. En de Britse gierzwaluwen doen het slecht: "
                    "tussen 1995 en 2017 ging hun aantal met 57 procent achteruit.\n\n"
                    "In Nederland ziet het er gelukkiger uit. Volgens de laatste schatting broeden hier "
                    "45.000 tot 80.000 paren, en in het Sovon-meetnet voor stadsvogels is de trend "
                    "stabiel. Daarnaast komen er in het voorjaar grote aantallen Scandinavische "
                    "gierzwaluwen langs. Het record van telpost Breskens: 41.365 gierzwaluwen op één "
                    "dag, 26 mei 2012.",
             bron=["klaassen2014", "newson2016", "finch2023", "wiki_nl"]),
    11: dict(regio="congo", live=AFRIKA,
             titel="Toch weleens een boom: over de oorspronkelijke woning van de gierzwaluw",
             tekst="Tien maanden in de lucht is de regel, maar bij de meeste vogels in de Zweedse "
                   "studie zaten er af en toe momenten van stilstand tussen. Waar ze dan zaten, weet "
                   "niemand precies. In Zweden zijn gierzwaluwen gezien die bij slecht weer de nacht "
                   "in een boom doorbrachten.\n\n"
                   "Een boom is voor een gierzwaluw minder vreemd dan je denkt. Voordat er huizen "
                   "waren, broedden ze in holtes in oude bomen en rotsen. Dat de soort nu vooral "
                   "onder dakpannen zit, is eigenlijk een noodgreep.",
             weetje="In het oerbos van Białowieża, in het noordoosten van Polen, broeden nog zo'n 600 "
                    "gierzwaluwen in oude spechtenholen. In het Schotse Caledonian Forest zit een "
                    "kleine kolonie in spechtengaten en nestkasten in bomen. En op Corsica broeden "
                    "gierzwaluwen in oude Corsicaanse dennen. Franse onderzoekers beschrijven dat als "
                    "oorspronkelijk gedrag dat daar al lang standhoudt, al gaat het om kleine "
                    "aantallen. Ze pleiten daarom voor bescherming van de oude dennenbossen.\n\n"
                    "Dat ze nu vooral in gebouwen zitten, komt doordat oerbos met oude, holle bomen in "
                    "bijna heel Europa is verdwenen. Kieren onder dakpannen, in gevels en onder "
                    "dakranden werden het alternatief. Dat maakt ze kwetsbaar: als een rij huizen "
                    "wordt gerenoveerd of geïsoleerd, verdwijnt een kolonie in één keer. In Polen "
                    "verdween de gierzwaluw het eerste jaar na het isoleren van een flatwijk zelfs "
                    "helemaal. Daarover meer in het voorjaar.\n\n"
                    "Een detail uit de oude bomen dat nog steeds geldt: een gierzwaluwnest bestaat uit "
                    "materiaal dat ze in de lucht vangen, zoals veertjes en pluis, aan elkaar geplakt "
                    "met speeksel. Terwijl ze weg zijn, eten kleermotten en tapijtkevers het meeste "
                    "daarvan op, op de veerschachten na.",
             bron=["boom", "hedenstrom2016", "thibault2020", "wiki", "dulisz2022"]),
    12: dict(regio="congo", live=AFRIKA,
             titel="Slapen in de vlucht: wat we weten van fregatvogels, en wat we vermoeden van gierzwaluwen",
             tekst="Een gierzwaluw die tien maanden in de lucht blijft, moet ergens slapen. Op de "
                   "weerradar zie je ze elke avond in de schemering opklimmen tot zo'n 2,5 kilometer "
                   "hoogte. Maar hoe slaap je zonder neer te storten?\n\n"
                   "Dit is een van de grote open vragen over de gierzwaluw: niemand heeft ooit de "
                   "hersenen van een vliegende gierzwaluw gemeten. Het dichtst bij een antwoord kwam "
                   "een experiment met een heel andere vogel.",
             weetje="Een internationaal team zette bij fregatvogels een klein apparaatje op de kop dat "
                    "de hersengolven meet, een eeg. Fregatvogels vliegen dagenlang boven zee zonder te "
                    "landen, net als gierzwaluwen boven Afrika. De metingen liepen tot tien dagen "
                    "achter elkaar.\n\n"
                    "De fregatvogels sliepen inderdaad in de vlucht, soms met één hersenhelft "
                    "tegelijk, soms met beide tegelijk. Dat laatste was een verrassing: men nam altijd "
                    "aan dat een vliegende vogel maar met één helft kan slapen, zodat de andere helft "
                    "kan blijven sturen en opletten. Nog verrassender was hoe weinig ze sliepen: "
                    "gemiddeld 0,69 uur per dag, zo'n veertig minuten. Dat is 7,4 procent van wat "
                    "dezelfde vogels op het land sliepen. Ze sliepen in de lucht dus ruim dertien keer "
                    "zo weinig.\n\n"
                    "Of gierzwaluwen het net zo doen, weet niemand. Bij een vogel van 40 gram is zo'n "
                    "meting een stuk lastiger. Wat we wel weten: in de avondschemering klimmen ze op, "
                    "vaak in groepjes, tot hoog boven de grond. Misschien slapen ze daar ook, ver boven "
                    "alle obstakels, maar zeker is het niet. Wie het als eerste meet, heeft een mooi "
                    "artikel te pakken.",
             bron=["rattenborg2016", "dokter2013", "nilsson2019"]),
    13: dict(regio="congo", live=AFRIKA,
             titel="Koffers pakken: waarom de terugreis eerst een flink eind naar het westen gaat",
             tekst="Eind maart vertrekken de eerste vogels uit het Congobekken. De vroegste "
                   "Nederlandse loggervogel ging op 29 maart, gemiddeld was het 8 april, en de laatste "
                   "vertrok pas op 24 april. Niet meteen naar het noorden, maar eerst een flink eind "
                   "naar het westen, naar Liberia en omstreken.\n\n"
                   "Waarom die omweg? Voor een vogel die thuis zo snel mogelijk een goede nestplek wil "
                   "bemachtigen, lijkt de kortste weg logisch. Maar de kortste weg is niet altijd de "
                   "snelste, en zeker niet de best gevulde.",
             weetje="Zweedse onderzoekers analyseerden 72 loggerroutes van gierzwaluwen om te zien hoe "
                    "ze de Sahara aanpakken. In het najaar steken ze op een breed front over door de "
                    "westelijke Sahara. In het voorjaar zijn er drie routes: een westelijke, een "
                    "centrale en een oostelijke over het Arabisch schiereiland. De meeste vogels kiezen "
                    "de westelijke.\n\n"
                    "Op die westelijke route stoppen ze eerst in West-Afrika. Opvallend: ook als de "
                    "wind daar gunstig stond, bleven ze hangen. Ze wachtten dus niet op goede wind, "
                    "maar waren aan het eten, om vet op te bouwen voor de oversteek. De westelijke "
                    "route gaf in het voorjaar ook meer rugwind dan de centrale; in het najaar was "
                    "dat verschil er niet.\n\n"
                    "De verklaring volgens de onderzoekers: in West-Afrika vinden ze in het voorjaar "
                    "rijke zwermen insecten, en daarna helpt de wind ze snel naar het noorden. Eten en "
                    "meewind, de twee dingen die een trekvogel nodig heeft, liggen daar op één route. "
                    "Dat verklaart waarschijnlijk ook waarom ze terug een andere weg nemen dan heen: "
                    "in het najaar via de Sahel naar het oosten, in het voorjaar via de Golf van "
                    "Guinee naar het westen. Een grote lus.",
             bron=["klaassen2014", "akesson2016"]),
    # ---------------------------------------------------------------- terugreis
    14: dict(regio="golf", live=["wind"], koers=(290, "westnoordwesten"),
             titel="Recht over de Golf van Guinee: waarom open zee voor een gierzwaluw geen obstakel is",
             tekst="Deze weken steken ze over: van het Congobekken in een vrijwel rechte lijn naar "
                   "Liberia, dwars over de Golf van Guinee. Hemelsbreed is dat zo'n 3.500 kilometer, "
                   "en een flink deel ervan ligt boven open zee. Alle Nederlandse loggervogels kozen in "
                   "het voorjaar die rechte lijn, richting westnoordwest.\n\n"
                   "Voor veel trekvogels is open zee een gok: wie daar in slecht weer belandt, kan "
                   "nergens landen. Voor een gierzwaluw maakt dat weinig uit, want die landt toch al "
                   "nooit. Wat wel uitmaakt, is de wind.",
             weetje="Zweedse onderzoekers volgden gierzwaluwen uit het noorden van Europa met "
                    "lichtloggers en rekenden voor elke route uit hoeveel rugwind de vogels kregen. In "
                    "het voorjaar leverden de routes 20 procent meer rugwind op dan in het najaar. Juist "
                    "als er haast is, maken ze dus slim gebruik van de wind.\n\n"
                    "Hoeveel dat scheelt, is simpel te rekenen. Wie een etmaal vliegt met 20 kilometer "
                    "per uur rugwind, schuift alleen daardoor al 480 kilometer op. Een etmaal tegenwind "
                    "kost net zoveel. Voor een vogel die in het voorjaar op een vliegdag gemiddeld zo'n "
                    "780 kilometer haalt, is dat een groot deel van de dagafstand.\n\n"
                    "Ook de meeste Zweedse gierzwaluwen komen in het voorjaar via West-Afrika terug. "
                    "Volgens onderzoek aan 72 routes waait daar in het voorjaar meer rugwind dan op de "
                    "route dwars door de Sahara, en zwermen er volop insecten: precies wat een haastige "
                    "gierzwaluw zoekt. Het weerblok hierboven laat zien of de wind deze week boven de "
                    "Golf meezit.",
             bron=["klaassen2014", "akesson2021", "akesson2016"]),
    15: dict(regio="liberia", live=AFRIKA,
             titel="Tankstation Liberia: bijtanken voor de Sahara, zonder ooit te landen",
             tekst="Liberia is het tankstation van de terugreis. Alle gevolgde Nederlandse vogels "
                   "stopten in West-Afrika, sommige wekenlang. Een vogel uit Noordhorn bleef twintig "
                   "dagen in Liberia, stopte daarna nog vier dagen in Marokko en was op 7 mei "
                   "thuis.\n\n"
                   "Waarom zo lang blijven hangen, als je haast hebt om thuis een nestplek te "
                   "bemachtigen? Omdat er een woestijn tussen zit. Wie de Sahara over wil, moet eerst "
                   "vet opbouwen.",
             weetje="'Stoppen' betekent bij een gierzwaluw niet landen. Het betekent: een tijd in "
                    "hetzelfde gebied rondvliegen en eten, in plaats van in één richting door te "
                    "vliegen. Op de loggers zie je dat als een plek waar de vogel dagenlang blijft "
                    "hangen.\n\n"
                    "Zweedse onderzoekers zagen dat gierzwaluwen in West-Afrika bleven, ook als de "
                    "wind daar gunstig stond om door te vliegen. Ze wachtten dus niet op het weer; ze "
                    "waren aan het eten. In het voorjaar vinden ze daar rijke zwermen insecten.\n\n"
                    "Die stop maakt de rest van de reis snel. Volgens een Zweedse studie uit 2021 "
                    "haalden gierzwaluwen uit Noord-Europa gemiddeld 570 kilometer per dag, met als "
                    "uitschieter 832 kilometer per dag over "
                    "negen dagen. Dat is veel sneller dan voor gierzwaluwen was voorspeld. Volgens de "
                    "onderzoekers lukt dat alleen met drie dingen tegelijk: snel bijtanken tijdens de "
                    "stops, onderweg blijven eten, en slim gebruikmaken van rugwind.",
             bron=["klaassen2014", "akesson2016", "akesson2021"]),
    16: dict(regio="liberia", live=AFRIKA,
             titel="Wat zit er in de bek van een gierzwaluw? Op het vliegveld van Barcelona keken ze het na",
             tekst="De meeste trekvogels vliegen een stuk, stoppen lang om op te vetten en vliegen dan "
                   "weer verder. Gierzwaluwen eten onderweg gewoon door. Een gemiddelde trekvogel heeft "
                   "voor elke vliegdag zo'n zeven dagen bijtanken nodig; bij gierzwaluwen is dat "
                   "ongeveer één op één.\n\n"
                   "Maar wat eten ze dan precies, daarboven? Dat is lastig te onderzoeken bij een "
                   "vogel die je bijna nooit in handen krijgt. Spaanse onderzoekers vonden een "
                   "onverwachte, wat lugubere bron.",
             weetje="Op het vliegveld van Barcelona komen gierzwaluwen weleens in botsing met "
                    "vliegtuigen. De onderzoekers verzamelden 72 van zulke slachtoffers, gewone "
                    "gierzwaluwen en alpengierzwaluwen, en keken in hun bek. Bij 31 vogels zaten resten "
                    "van gevleugelde mieren: dieren van een bruidsvlucht, het moment waarop "
                    "mierenkolonies massaal gevleugelde mannetjes en koninginnen de lucht in sturen. Ze "
                    "vonden zestien soorten mieren, vooral mannetjes.\n\n"
                    "De bruidsvluchten piekten 's ochtends vroeg en 's avonds. Dat kan komen doordat "
                    "mieren de middaghitte mijden, maar ook doordat gierzwaluwen dan juist jagen. "
                    "Temperatuur, luchtvochtigheid, wind en regen verschilden niet tussen dagen met en "
                    "zonder mieren in de bek. Zo werden de gierzwaluwen per ongeluk meetinstrumenten "
                    "voor iets waar biologen nauwelijks gegevens over hebben.\n\n"
                    "Uit Italiaans onderzoek aan de uitwerpselen van gierzwaluwen weten we dat ze "
                    "vooral vliesvleugeligen eten, de groep van mieren, wespen en bijen, en daarnaast "
                    "kevers. Een bruidsvlucht met duizenden mieren tegelijk is voor een "
                    "gierzwaluw een gedekte tafel.",
             bron=["klaassen2014", "akesson2012", "garcia2026", "costanzo2024"]),
    17: dict(regio="marokko", live=["wind"], koers=(20, "noordnoordoosten"),
             titel="782 kilometer per dag: de sprint over de Sahara, met een lagedrukgebied als lift",
             tekst="Na Liberia gaat het hard: noordnoordoost, over de Sahara, en bij de meeste vogels "
                   "nog een korte stop in Marokko. Elf van de zestien Nederlandse trajecten hadden na de "
                   "woestijn nog een stop in Noordwest-Afrika.\n\n"
                   "In het voorjaar is er haast. Wie het eerst terug is, heeft de beste kans op zijn "
                   "oude nestplek en zijn oude partner. In het najaar wacht er geen nest, en dat zie "
                   "je terug in de snelheid.",
             weetje="Op vliegdagen haalden de Nederlandse vogels in het voorjaar gemiddeld 782 "
                    "kilometer per dag, de snelste ruim 1.200. In het najaar was dat 420 kilometer per "
                    "vliegdag. Ook over de hele reis gerekend, met de stops erbij, ging de terugreis "
                    "anderhalf keer zo snel als de heenreis: 8.852 kilometer in 30 dagen, tegen 8.914 "
                    "kilometer in 45 dagen.\n\n"
                    "Hoe doe je dat met een vogel van 40 gram? Niet door harder te klapwieken, maar door "
                    "het weer te gebruiken. In het voorjaar liften gierzwaluwen mee op lagedrukgebieden: "
                    "aan de voorkant daarvan stroomt warme lucht uit het zuidwesten naar het noorden. "
                    "In het najaar laten ze zich meevoeren door de noordoostenwind aan de achterkant van "
                    "zo'n gebied.\n\n"
                    "Het weerblok hierboven laat zien hoe de wind deze week boven Marokko staat. Waait "
                    "er een stevige wind uit het zuiden of zuidwesten, dan gaat het hard.",
             bron=["klaassen2014", "wiki"]),
    18: dict(regio="spanje", live=["wind"], koers=(20, "noordnoordoosten"),
             titel="Bijna thuis, als het weer meezit: wat een koude, natte lente in Zuid-Europa met ze doet",
             tekst="Ze zitten nu ergens tussen Marokko en Frankrijk. De vroegste gevolgde Nederlandse "
                   "vogel was op 3 mei thuis. Maar of het deze week opschiet, hangt vooral af van het "
                   "weer in Spanje en Frankrijk.\n\n"
                   "In 2018 ging het mis: veel gierzwaluwen kwamen laat aan, omdat het in Zuid-Europa "
                   "lang koud en nat was geweest, en liefhebbers maakten zich zorgen.",
             weetje="Koud en nat weer is voor een gierzwaluw dubbel vervelend. Insecten vliegen dan laag "
                    "of helemaal niet, en vliegen kost juist meer energie. Ze passen hun gedrag daarop "
                    "aan: bij slecht weer volgen ze rivieren, omdat daar meer te eten is, en boven "
                    "water komen grote groepen samen. Groepen van 2.000 gierzwaluwen boven ondergelopen "
                    "grindgaten, meren en moerassige rivierdelta's zijn geen uitzondering; zulke vogels "
                    "kunnen van wel 100 kilometer ver komen.\n\n"
                    "Voor de broedvogels die nog onderweg zijn, betekent een koude lente vooral "
                    "vertraging. Met mooi weer kan het juist vroeg: de eerste broedvogels kunnen al "
                    "half april terug zijn.\n\n"
                    "Het weerblok hierboven laat zien hoe de wind deze week boven Spanje staat. Staat er "
                    "een zuidelijke wind, dan kunnen ze er wel eens eerder zijn dan gemiddeld.",
             bron=["klaassen2014", "fitis2018", "wiki", "wiki_nl"]),
    # ---------------------------------------------------------------- broedseizoen
    19: dict(regio="strijen", live=THUIS,
             titel="Welkom thuis! 8.852 kilometer in dertig dagen, en dan de vertrouwde kast weer in",
             tekst="Deze week is het zover, of het is al gebeurd: gemiddeld komen ze rond 8 mei in "
                   "Nederland aan. Bij de nestkastcamera's was de eerste ouder gemiddeld zelfs al rond 3 "
                   "mei terug in de kast. Jij weet beter dan deze krant wanneer de eerste boven de stal "
                   "gierde. Antwoord op deze mail, dan weet Koen het ook.\n\n"
                   "De vogels die nu terug zijn, hebben een flinke reis achter de rug. De terugreis van "
                   "het Congobekken naar Nederland duurde bij de loggervogels gemiddeld 30 dagen en "
                   "8.852 kilometer. Daarvan waren er maar twaalf echte vliegdagen; de rest was "
                   "bijtanken.",
             weetje="Gierzwaluwen zijn honkvast. Paren blijven vaak jaren bij elkaar en komen jaar na "
                    "jaar terug naar dezelfde nestplek en dezelfde partner. Na ruim negen maanden "
                    "afwezigheid wordt het nest eerst opgeknapt met nieuw materiaal dat ze in de lucht "
                    "vangen.\n\n"
                    "Niet iedereen komt tegelijk. Eerst de broedvogels, in juni de onvolwassen vogels, "
                    "en pas eind juni of begin juli de jongen van vorig jaar. In mei komen er "
                    "bovendien nog grote aantallen Scandinavische gierzwaluwen langs, op weg naar het "
                    "noorden. Een gierzwaluw boven Strijen in mei is dus niet altijd een Strijense.\n\n"
                    "Het blijft bijzonder dat jouw vogels hun kast terugvinden na bijna 18.000 kilometer "
                    "heen en terug, via Spanje, de Sahel, het Congobekken, Malawi, Liberia en Marokko. "
                    "Hoe ze dat precies doen, weet niemand. Maar elk jaar weer vinden ze dat ene gaatje "
                    "terug.",
             bron=["klaassen2014", "camera", "wiki", "wiki_nl"]),
    20: dict(regio="strijen", live=THUIS,
             titel="Eerst de kast terugveroveren: twee uur worstelen om een holletje onder de pannen",
             tekst="Wie terugkomt, wil zijn oude plek terug. Dat gaat niet altijd netjes. Goede "
                   "nestplekken zijn schaars, en er vliegen in mei ook gierzwaluwen rond die nog geen "
                   "plek hebben.\n\n"
                   "Die schaarste is grotendeels ons werk. Gierzwaluwen broeden in kieren onder "
                   "dakpannen, in gevels en onder dakranden. Bij renovatie en isolatie verdwijnen die "
                   "gaatjes, vaak zonder dat iemand het merkt.",
             weetje="Op camerabeelden uit een nestkast duurde een gevecht om de nestplaats ruim twee "
                    "uur. De vogels grijpen elkaar vast tot er één het opgeeft. Vaak zit er een "
                    "liefdesdrama achter. Wie als eerste terug is, wacht op de oude partner, maar na "
                    "enkele dagen tot een week lokt hij of zij een nieuwe naar de nestplek. Komt de oude "
                    "partner daarna alsnog, dan vechten de twee van hetzelfde geslacht het uit.\n\n"
                    "Hoe hard het verdwijnen van nestplekken aankomt, liet een Pools onderzoek zien. In "
                    "een woonwijk werden flats geïsoleerd. In het eerste jaar daarna was de huismus met "
                    "66 procent afgenomen, de kauw met 68, de spreeuw met 70, en de gierzwaluw met 100 "
                    "procent: helemaal weg. De onderzoekers hingen 132 nestkasten van vijf typen op, en "
                    "na vijf jaar waren de aantallen terug op ongeveer de helft.\n\n"
                    "In Duitsland is het door regelgeving gangbaar om bij renovatie nestkasten op te "
                    "hangen ter compensatie. In Groot-Brittannië liep een politiek debat over het "
                    "verplicht inmetselen van gierzwaluwstenen in nieuwbouw. Onderzoekers die dat debat "
                    "analyseerden, zagen dat beleidsmakers daarin vooral naar menselijke belangen "
                    "keken, en nauwelijks naar die van de vogels.",
             bron=["gevecht", "wiki_nl", "dulisz2022", "schaub2016", "kronenberg2025"]),
    21: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Eieren: waarom een gierzwaluw er maar twee of drie legt, en waarom de jongste het zwaarst heeft",
             tekst="In de bezette kasten vallen de eerste eieren. Bij de Nederlandse nestkastcamera's "
                   "viel het eerste ei gemiddeld rond 19 mei, en de meeste eieren worden gelegd in de "
                   "tweede helft van mei en de eerste helft van juni. Twee of drie, meer niet, en één "
                   "legsel per jaar.\n\n"
                   "Waarom zo weinig? Een gierzwaluw moet al het voer voor zijn jongen in de lucht "
                   "vangen, bolletje voor bolletje. Meer monden dan de ouders kunnen voeden, heeft "
                   "geen zin.",
             weetje="Italiaanse onderzoekers wogen gierzwaluwjongen in een kolonie in Noord-Italië "
                    "regelmatig, om te zien wat bepaalt of een jong het haalt. De eieren komen niet "
                    "allemaal tegelijk uit, en die volgorde bleek belangrijk: hoe later een jong uit "
                    "het ei kwam, hoe groter de kans dat het stierf. Van de vierde jongen, in de "
                    "enkele nesten met vier, overleefde er niet één.\n\n"
                    "Ook de groei verschilde. Jongen in grote broedsels werden minder zwaar dan jongen "
                    "in kleine. Laat in het seizoen geboren jongen groeiden sneller, maar werden minder "
                    "zwaar. De onderzoekers denken dat die late jongen hun groei aanpassen aan het "
                    "naderende vertrek naar Afrika: liever op tijd klaar dan zwaar.\n\n"
                    "In de Nederlandse camerakasten lagen gemiddeld 2,5 eieren per nest. Twee jongen "
                    "is voor gierzwaluwouders dus de norm; een derde is een gok die in een goed jaar "
                    "uitpakt.",
             bron=["camera", "bergeijk", "sicurella2015"]),
    22: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Lokker aan: wat 477 Duitse nestkasten leren over hoe je gierzwaluwen verleidt",
             tekst="Het lokkerseizoen is begonnen. Er vliegen nu ook vogels rond die nog geen plek "
                   "hebben, en voor die vogels helpt een beetje reclame. Het advies: speel het geluid "
                   "zo dicht mogelijk bij de ingang af, 's ochtends tot 13 uur en 's avonds van 18 uur "
                   "tot zonsondergang, van eind mei tot eind juli. Zodra een kast bezet is, stop je.\n\n"
                   "Maar waar hang je een kast het best? Daar is in Duitsland op grote schaal naar "
                   "gekeken.",
             weetje="In een Duitse stad volgden onderzoekers 477 gierzwaluwkasten, de meeste "
                    "opgehangen als compensatie op gerenoveerde flats. 24,3 procent was bewoond, en op "
                    "de meeste gebouwen broedden daarna minstens zoveel gierzwaluwen als vóór de "
                    "renovatie. In een wijk waar bijna alle gebouwen waren gerenoveerd, zat zelfs een "
                    "opvallend dichte kolonie in kasten.\n\n"
                    "Met een statistisch model zochten ze uit welke eigenschappen van een kast het "
                    "verschil maakten. Verreweg het belangrijkst: het aantal kasten in de buurt. Ook "
                    "de leeftijd van de kast telde mee, de richting van de gevel, de hoogte, en of de "
                    "kast op de muur hing of erin was ingebouwd. Het type kast maakte nauwelijks uit.\n\n"
                    "Hun advies: hang kasten een paar meter uit elkaar, dicht onder de dakrand. "
                    "Gierzwaluwen broeden graag in groepjes, en dat zie je hier terug: één eenzame kast "
                    "is een gok, een rijtje is een uitnodiging.",
             bron=["fiche", "schaub2016"]),
    23: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Drie weken broeden op een nest van wat er voorbij waaide, en dat is steeds vaker plastic",
             tekst="Er wordt gebroed. Saai voor de camera, cruciaal voor de vogel. De broedduur is 18 tot "
                   "22 dagen; iemand met een camera in de kast telde bij zijn paar precies 21 dagen.\n\n"
                   "Waar ze op zitten, is bijzonder. Een gierzwaluwnest wordt gemaakt van wat de ouders "
                   "in de lucht vangen: veertjes, zaadpluis, draadjes, aan elkaar geplakt met speeksel. "
                   "Daarmee is het nest een soort luchtmonster: het laat zien wat er in de lucht rond "
                   "de kolonie zweeft.",
             weetje="Een Europees team bekeek 487 nesten van drie soorten gierzwaluwen, in 25 kolonies "
                    "verspreid over zeven landen. In 36,5 procent van de nesten zat door mensen gemaakt "
                    "materiaal, vooral plastic. Bij de vale gierzwaluw was het extreem: 85 procent van de "
                    "nesten bevatte plastic, een van de hoogste percentages die bij vogels bekend zijn. "
                    "Hoe meer het landschap rond de kolonie door mensen was bebouwd en gebruikt, hoe "
                    "groter de kans op plastic.\n\n"
                    "De onderzoekers zien het als het eerste bewijs dat een diersoort rechtstreeks in "
                    "aanraking komt met plastic dat door de lucht zweeft. Verstrikt raken gebeurde "
                    "gelukkig zelden: vier gevallen, weinig vergeleken met andere vogels.\n\n"
                    "Het plastic zit niet alleen in het nest. In ander onderzoek bevatte 33 procent van "
                    "de poepzakjes van jongen en 52 procent van de uitwerpselen van volwassen "
                    "gierzwaluwen vezels van menselijke makelij. Een deel daarvan was echt plastic, "
                    "zoals PET, of cellofaan. Gierzwaluwen slikken die vezels waarschijnlijk per "
                    "ongeluk in tijdens het jagen, en kunnen ze zo met het voer doorgeven aan hun "
                    "jongen.",
             bron=["fiche", "fitis2018", "wiki", "wiki_nl", "luna2024", "costanzo2024"]),
    24: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Week één: blind, kaal en keurig schoon, want de ouders ruimen de poep op",
             tekst="In de eerste kasten zijn de jongen uit het ei. Bij de Nederlandse nestkastcamera's "
                   "kwam het eerste jong gemiddeld rond 10 juni uit. De eerste week zijn de jongen "
                   "blind en kaal, en ze groeien hard. Een nestkastdagboek telde de eerste drie dagen "
                   "15 tot 20 voerbeurten per dag; na vijf dagen waren de jongen al zo'n zes centimeter "
                   "lang.\n\n"
                   "Wat erin gaat, moet er ook weer uit. In een holte onder de pannen is dat een "
                   "probleem: een vies nest trekt parasieten en ziektes aan.",
             weetje="De jongen poepen in een zakje: een dun vliesje om de uitwerpselen heen, zodat een "
                    "ouder het in één keer kan weghalen. Van gierzwaluwouders is bekend dat ze die "
                    "zakjes soms opeten. Biologen vragen zich al lang af of dat alleen hygiëne is, of "
                    "dat de ouders er ook energie uit terugwinnen.\n\n"
                    "Onderzoekers in Israël zochten het uit. Ze verzamelden na het uitvliegen 224 "
                    "poepzakjes uit negen nesten, droogden ze en verbrandden ze in een calorimeter, een "
                    "vat waarin je meet hoeveel warmte iets bij verbranding afgeeft. Gemiddeld zat er "
                    "1,94 kilojoule in één zakje. Zwaardere zakjes bevatten meer energie, en zakjes uit "
                    "hetzelfde nest leken meer op elkaar dan op die uit andere nesten.\n\n"
                    "Of de ouders er echt iets aan hebben, is nog niet bewezen: daarvoor moet je weten "
                    "hoe vaak ze een zakje eten en hoeveel ze ervan verteren. Dat schrijven de "
                    "onderzoekers zelf ook. Maar het idee is mooi: een ouder die de hele dag insecten "
                    "vangt voor zijn jongen, krijgt een klein deel daarvan langs de achterkant terug.",
             bron=["camera", "fitis2018", "hahn2026"]),
    25: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Volhouden loont: waarom een nieuwe kast soms jaren leeg hangt, en wie er nu langs komt kijken",
             tekst="Hangt er een kast nog leeg terwijl de lokker al weken speelt? Dat is normaal. "
                   "Gierzwaluwen kiezen langzaam en onthouden goed. In het blad Fitis beschreef een "
                   "liefhebber hoe het afspelen van gierzwaluwgeluiden na lang proberen eindelijk een "
                   "broedpaar opleverde.\n\n"
                   "En juist nu komt er nieuw publiek langs: de jonge gierzwaluwen van vorige jaren, die "
                   "nog geen nest hebben.",
             weetje="De onvolwassen gierzwaluwen komen in juni, de jongen van vorig jaar pas eind juni "
                    "of begin juli, en ze blijven hooguit een maand. Het lokadvies loopt daarom door "
                    "tot eind juli: wie een kast nu laat horen, roept ook deze toekomstige "
                    "broedvogels.\n\n"
                    "Hoe lang herstel kan duren, laat het Poolse onderzoek zien waarin flats werden "
                    "geïsoleerd en alle gierzwaluwen verdwenen. Met 132 nieuwe nestkasten kwam het "
                    "herstel op gang, maar pas na vijf jaar zaten de aantallen op ongeveer de helft "
                    "van vroeger. In Duitsland bleek het aantal kasten in de buurt de belangrijkste "
                    "factor, en ook de leeftijd van een kast speelde mee.\n\n"
                    "Kortom: één kast is een gok, een rijtje kasten met een lokker is een uitnodiging, en "
                    "een paar jaar wachten is eerder regel dan uitzondering.",
             bron=["fitis2023", "wiki_nl", "fiche", "dulisz2022", "schaub2016"]),
    26: dict(regio="strijen", live=THUIS_LOKKER,
             titel="De voedselbal: wat er precies in zit, en waarom bladluizen minder belangrijk bleken dan gedacht",
             tekst="Een gierzwaluw komt niet voor één vliegje terug naar het nest. Hij komt pas als het "
                   "de moeite waard is. De ouders plakken honderden insecten met speeksel aan elkaar tot "
                   "een voedselbal, die ze in hun keel meenemen. Een flink jong krijgt er zo'n twintig "
                   "per dag.\n\n"
                   "Wat er in zo'n bal zit, zegt iets over de lucht boven het land. Want als de "
                   "gierzwaluw het moeilijk heeft, ligt het voor de hand om naar de insecten te kijken.",
             weetje="Britse onderzoekers vergeleken voedselballen uit een kolonie in Suffolk met de "
                    "vangst van een zuigval in de buurt: een 12 meter hoge buis die dag in dag uit "
                    "insecten uit de lucht zuigt. De ballen bevatten verhoudingsgewijs veel meer grote "
                    "insecten, zoals koolzaadglanskevers en koolzaadaardvlooien. Kleine diertjes als "
                    "bladluizen, sluipwespjes en tripsen, waar de zuigval vol van zat, kwamen er "
                    "relatief weinig in voor. Gierzwaluwen kiezen dus wat ze vangen.\n\n"
                    "Dat past bij een andere Britse studie naar de oorzaak van de achteruitgang. De "
                    "hoeveelheid bladluizen in de lucht was in grote delen van Engeland flink "
                    "afgenomen, maar dat hing niet samen met hoe het de gierzwaluwen verging. Het weer "
                    "wel: nattere zomers betekenden kleinere broedsels, meer mislukte nesten en minder "
                    "overlevende jongen.\n\n"
                    "Een mooi bijeffect: koolzaadglanskevers en aardvlooien zijn plagen in de landbouw. "
                    "Een kolonie gierzwaluwen is dus ook een gratis plaagbestrijder. De onderzoekers "
                    "noemen ook de keerzijde: wat er op die gewassen wordt gespoten, kan via die "
                    "insecten bij de gierzwaluwen terechtkomen.",
             bron=["voedselbal", "romanowski2024", "finch2023"]),
    27: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Slecht weer? Spaarstand: hoe een gierzwaluwgezin 's nachts de verwarming lager zet",
             tekst="Op koude, natte dagen vliegen er weinig insecten. De ouders blijven dan soms lang weg "
                   "om ergens anders eten te zoeken, en de jongen moeten het zonder stellen. Dat "
                   "overleven ze: ze laten hun lichaamstemperatuur zakken en verbruiken zo weinig "
                   "energie dat ze dagen zonder voer kunnen.\n\n"
                   "Lang was vooral bekend dat de jongen dat konden. Duits onderzoek liet in 2022 zien "
                   "dat het hele gezin in de kast in spaarstand kan gaan.",
             weetje="Tussen 2010 en 2015 hingen Duitse onderzoekers temperatuursensoren in tot vijftig "
                    "bewoonde nesten per seizoen. Van de 16.673 metingen lieten er 423 een flinke "
                    "nachtelijke daling van de nesttemperatuur zien, gemiddeld 8,6 graden. Dat was de "
                    "eerste aanwijzing.\n\n"
                    "In 2017 en 2018 gingen ze verder. Tijdens koude periodes maten ze in speciaal "
                    "ingerichte kasten hoeveel zuurstof het gezin verbruikte en hoeveel kooldioxide het "
                    "uitademde; daaruit bereken je de stofwisseling. Bij zes keer torpor zakte de "
                    "stofwisseling geleidelijk met gemiddeld 56 procent, en daalde de nesttemperatuur "
                    "7,6 graden. Op gewone nachten zakte de stofwisseling maar zo'n 33 procent. Het is "
                    "het eerste bewijs van torpor bij vrij levende gierzwaluwen in hun nest.\n\n"
                    "Waarom zo zuinig? Een gierzwaluw kan bij slecht weer niet even een rups of een "
                    "zaadje zoeken: hij leeft alleen van vliegende insecten. Zijn die er niet, dan is er "
                    "niets. Een beetje slecht weer is overigens geen ramp: in het warme, droge "
                    "Noord-Italië groeiden jongen juist beter op dagen met wat regen en wind. Dagenlang "
                    "kou en regen, dat is het probleem.",
             bron=["torpor", "wellbrock2022", "sicurella2015"]),
    28: dict(regio="strijen", live=THUIS_LOKKER,
             titel="112 kilometer per uur op eigen kracht: de snelheidsduivels van de screaming parties",
             tekst="Die gierende groepjes op zomeravonden rond je kasten heten in het vak 'screaming "
                   "parties'. Meestal gaat het om tien à twintig gierzwaluwen die rond de kolonie "
                   "vliegen en roepen, waarop de vogels in de nesten terugroepen. Later in het seizoen "
                   "vormen zich grotere groepen, hoger in de lucht.\n\n"
                   "Het is ook het snelste wat ze doen. Zweedse onderzoekers gingen er met snelle "
                   "camera's op af om te meten hoe snel precies.",
             weetje="Gemiddeld vlogen de vogels in die groepjes zo'n 75 kilometer per uur, twee keer zo "
                    "snel als tijdens de trek of 's nachts hoog in de lucht. Het record: "
                    "31,1 meter per seconde, ruim 112 kilometer per uur, horizontaal en op eigen "
                    "kracht.\n\n"
                    "Tijdens die snelle groepsvluchten klommen ze ook nog: gemiddeld 4 meter per "
                    "seconde. Maar wie sneller vooruit vloog, klom minder snel. Dat is precies wat je "
                    "verwacht van een vogel die op zijn maximale vermogen vliegt: wat hij in snelheid "
                    "stopt, kan niet meer in stijgen. Screaming parties zijn dus geen spelletje op halve "
                    "kracht.\n\n"
                    "In een duikvlucht gaat het nog harder: dan kunnen ze boven de 200 kilometer per uur "
                    "komen. En luister eens goed: gierzwaluwen roepen op twee toonhoogtes, en de hogere "
                    "is van het vrouwtje. Mannetjes en vrouwtjes zien er hetzelfde uit, maar aan het "
                    "geluid hoor je het verschil.",
             bron=["henningsson2010", "wiki", "wiki_nl"]),
    29: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Schemerklimmers: elke avond naar 2,5 kilometer hoogte, en waarom ze dat in groepjes doen",
             tekst="Let vanavond bij zonsondergang eens op: de gierzwaluwen boven je hoofd verdwijnen "
                   "recht omhoog. Op de weerradar is te zien dat ze in de avondschemering tot zo'n 2,5 "
                   "kilometer hoog klimmen, en bij zonsopkomst precies hetzelfde doen.\n\n"
                   "De vogels zonder nest brengen de nacht daarboven door; de broedvogels slapen in de "
                   "kast. Maar waarom zo hoog, en waarom ook 's ochtends? Dat is een van de mooiste "
                   "puzzels rond de gierzwaluw.",
             weetje="Nederlandse onderzoekers ontdekten met de weerradar van het KNMI dat de klim niet "
                    "alleen 's avonds maar ook 's ochtends plaatsvindt. Dat past slecht bij het idee dat "
                    "het alleen om een veilige slaaphoogte gaat. Hun vermoeden: boven in de lucht peilen "
                    "ze hoe de onderste luchtlaag in elkaar zit, en zien ze verre herkenningspunten en "
                    "naderend weer. Een ochtend- en avondcontrole van de navigatie.\n\n"
                    "Zweedse onderzoekers volgden de klimmers daarna met een volgradar, die een vogel "
                    "of groepje nauwkeurig kan volgen. Ze zagen iets opvallends: bij de avondklim en de "
                    "ochtenddaling vliegen gierzwaluwen vaak in groepjes, maar bij de avonddaling en de "
                    "ochtendklim juist alleen. Dat wijst erop dat de groep iets toevoegt, misschien "
                    "doordat ze samen betere informatie verzamelen of uitwisselen. Het kan ook een "
                    "voortzetting zijn van de screaming parties vlak voor de schemering.\n\n"
                    "Het blijft een raadsel. Maar als je vanavond een groepje recht omhoog ziet "
                    "verdwijnen, weet je dat ze aan iets beginnen wat de wetenschap nog niet helemaal "
                    "snapt.",
             bron=["dokter2013", "nilsson2019"]),
    30: dict(regio="strijen", live=THUIS_LOKKER,
             titel="Opdrukken en wegwezen: waarom jonge gierzwaluwen afvallen voor hun eerste vlucht",
             tekst="De jongen doen aan bodybuilding: ze drukken zich op hun vleugels op en tillen zich zo "
                   "van de bodem. Dan zijn ze weg, en ze komen niet terug om gedag te zeggen. Tot wel 90 "
                   "procent van de jongen vliegt 's avonds uit, tot diep in de schemering. Bij de "
                   "Nederlandse nestkastcamera's vlogen de laatste jongen gemiddeld rond 22 juli uit. "
                   "Eind juli mag de lokker dus uit.\n\n"
                   "Een jonge gierzwaluw die het nest verlaat, moet meteen alles kunnen: vliegen, jagen, "
                   "en binnen korte tijd op weg naar Afrika. Hoe bereid je je daarop voor in een donker "
                   "holletje?",
             weetje="Opvallend genoeg vallen gierzwaluwjongen af voordat ze uitvliegen. Italiaanse "
                    "onderzoekers die jongen regelmatig wogen, moesten hun groeimodel er speciaal op "
                    "aanpassen: eerst groeien de jongen naar een piekgewicht, daarna verliezen ze weer "
                    "gewicht tot het uitvliegen. Late jongen kwamen zelfs lichter de kast uit dan "
                    "vroege.\n\n"
                    "En die opdrukoefeningen, helpen die? Bij gierzwaluwen is dat niet gemeten, wel bij "
                    "spreeuwen, ook holenbroeders. Onderzoekers volgden spreeuwenjongen in de laatste "
                    "vijf dagen voor het uitvliegen. Die gingen inderdaad meer met hun vleugels slaan en "
                    "meer staan. Maar het gewichtsverlies en de vleugelgroei hingen daar niet mee samen, "
                    "en het aandeel rode bloedcellen, een maat voor uithoudingsvermogen, was zelfs iets "
                    "lager bij de jongen die het meest fladderden. Het 'trainen' lijkt dus geen echte "
                    "training. Misschien is het vooral ongeduld.\n\n"
                    "Wat wel zeker is: een uitgevlogen jong staat er alleen voor. Het trekt meteen naar "
                    "het zuiden, en de ouders vertrekken een paar dagen tot twee weken later.",
             bron=["gier2005", "wortelboer", "camera", "sicurella2015", "earle2025", "wiki_nl"]),
    # ---------------------------------------------------------------- herfsttrek
    31: dict(regio="frankrijk", live=["wind"], koers=(200, "zuidzuidwesten"),
             titel="Weg: eerst de jongen en de pechvogels, als laatste de moeders",
             tekst="De volwassen vogels zijn vertrokken of staan op het punt. Het wordt stil boven "
                   "de stal. Tot mei. Gemiddeld vertrokken de Nederlandse loggervogels op 23 juli; "
                   "de vroegste ging al op 13 juli, de laatste pas op 3 augustus. Bij de Nederlandse "
                   "nestkastcamera's verliet de laatste ouder de kast gemiddeld rond 28 juli.\n\n"
                   "Ze gaan niet allemaal tegelijk, en de volgorde is niet toevallig.",
             weetje="Als eerste vertrekken de vogels die niets meer te doen hebben: paren waarvan het "
                    "broedsel mislukte, de jongen van dit jaar, en de onvolwassen vogels die nog niet "
                    "broeden. De jongen wachten niet op hun ouders; ze gaan direct na het uitvliegen "
                    "op eigen houtje op weg. Daarna volgen de mannetjes die gebroed hebben, en als "
                    "allerlaatste de broedende vrouwtjes. Die blijven langer om hun vetreserve weer "
                    "aan te vullen.\n\n"
                    "Dat is logisch als je bedenkt wat een vrouwtje erop heeft zitten. Zij heeft de "
                    "eieren gemaakt, uit haar eigen reserves, en daarna samen met het mannetje weken "
                    "lang voedselballen aangesleept.\n\n"
                    "Hoe noordelijker, hoe later. Gierzwaluwen in Finland vertrekken pas in de tweede "
                    "helft van augustus, en Noord-Europese vogels worden in september en soms zelfs "
                    "in oktober nog als doortrekker in West-Europa gezien. Een gierzwaluw boven "
                    "Strijen in half augustus kan dus prima een Fin of een Zweed zijn.",
             bron=["klaassen2014", "camera", "wiki", "wiki_nl"]),
    32: dict(regio="spanje", live=["wind"], koers=(200, "zuidzuidwesten"),
             titel="Eerst naar Spanje, en drinken zonder te landen: remmen boven het water",
             tekst="De eerste etappe gaat naar het zuidzuidwesten, naar het Iberisch schiereiland. "
                   "Daar houden de meeste even pauze. Tien van de zestien gevolgde Nederlandse "
                   "trajecten hadden een stop in Spanje of Portugal; een vogel uit Noordhorn bleef "
                   "er zeven dagen.\n\n"
                   "Bijtanken in de nazomerhitte van Spanje betekent ook: drinken. En dat doet een "
                   "gierzwaluw, net als al het andere, in de vlucht. Hij scheert over het water en "
                   "schept een slokje met zijn snavel. Hoe hij dat doet zonder erin te vallen, is pas "
                   "kort geleden goed bekeken.",
             weetje="Franse onderzoekers filmden drinkende gierzwaluwen boven drie plassen bij Rennes "
                    "met meerdere camera's tegelijk, zodat ze elke vlucht in drie dimensies konden "
                    "reconstrueren. Ze legden 163 drinkvluchten vast.\n\n"
                    "Hun verwachting was dat een gierzwaluw zuinig zou drinken: met vaart omlaag "
                    "glijden, op hoge snelheid het water raken en met diezelfde vaart weer omhoog. Zo "
                    "kost een slok bijna geen spierkracht. Maar zo deden ze het niet. Gierzwaluwen "
                    "die hoger of sneller aankwamen, raakten het water niet harder: ze remden af. Dat "
                    "deden ze met scherpe bochten, en soms door tegen de wind in aan te vliegen. Dat "
                    "kost energie, en de onderzoekers denken dat het om veiligheid gaat. Wie te hard "
                    "het water raakt, kan erin vallen, en voor een gierzwaluw is dat levensgevaarlijk.\n\n"
                    "Andere onderzoekers keken met een hogesnelheidscamera naar het moment van "
                    "contact. Op dat moment zetten gierzwaluwen hun vleugels in een V omhoog, en ze "
                    "passen die hoek voortdurend aan. Met een 3D-scan van een gierzwaluw en "
                    "computersimulaties van de luchtstroming rekenden ze uit dat een V-hoek tussen 30 "
                    "en 60 graden de draaikrachten zo klein mogelijk houdt. Zo blijft de vogel "
                    "stabiel terwijl zijn snavel door het water trekt. Ingenieurs hopen er wendbare "
                    "drones mee te bouwen.",
             bron=["klaassen2014", "ruaux2023", "cui2024"]),
    33: dict(regio="sahara", live=["wind"], koers=(180, "zuiden"),
             titel="Een omweg van zestig procent: waarom de kortste weg niet de snelste is",
             tekst="Nu de Sahara. Wie een liniaal pakt, ziet dat de route naar Congo een flinke "
                   "omweg is. Gierzwaluwen hebben geen liniaal, maar wel de wind. De herfstroute van "
                   "de Nederlandse vogels was gemiddeld zo'n 60 procent langer dan de kortst mogelijke "
                   "weg: eerst naar het zuidzuidwesten, over de westelijke Sahara, en pas in de Sahel "
                   "naar het oosten.\n\n"
                   "Is dat dom? Niet als je bedenkt dat een gierzwaluw onderweg ook moet eten en "
                   "drinken, en dat tegenwind duur is.",
             weetje="Zweedse onderzoekers analyseerden 72 routes van gierzwaluwen met een logger. In "
                    "het najaar staken die de westelijke Sahara over in een breed front. In het "
                    "voorjaar zagen ze drie routes: een westelijke, een centrale en een oostelijke over "
                    "het Arabisch Schiereiland, waarbij de meeste vogels de westelijke namen.\n\n"
                    "Het verschil tussen de seizoenen was groot. In het najaar trokken de gierzwaluwen "
                    "langzamer, maakten ze grotere omwegen en stopten ze vaker. In het voorjaar ging "
                    "het sneller en rechter. De onderzoekers zien de westelijke route als een "
                    "combinatie van goede wind en rijke voedselplekken met zwermende insecten.\n\n"
                    "Rekenen we het na voor de Nederlandse vogels: de heenreis was gemiddeld 8.914 "
                    "kilometer. Als dat 60 procent langer is dan de kortste weg, dan is die kortste weg "
                    "zo'n 5.600 kilometer. Ze vliegen dus ruim 3.000 kilometer extra, en komen toch "
                    "goed aan. Een omweg met eten onderweg en wind mee is voor een vogel die vliegend "
                    "eet beter dan een rechte lijn over kale woestijn met wind tegen.",
             bron=["klaassen2014", "akesson2016"]),
    34: dict(regio="sahel", live=AFRIKA,
             titel="Pitstop Niger: wat de vale gierzwaluw leert over achter de regen aan vliegen",
             tekst="Na de woestijn buigen ze af naar het oosten, door de Sahel. Daar is het nu "
                   "regentijd, en dus is er eten. Dertien van de zestien Nederlandse trajecten hadden "
                   "een stop ten zuiden van de Sahara, vaak in Niger. Een vogel uit Noordhorn bleef er "
                   "21 dagen.\n\n"
                   "Hoe nauw gierzwaluwen het weer in Afrika volgen, is het best onderzocht bij hun "
                   "neef, de vale gierzwaluw. Die broedt in Zuid-Europa, bijvoorbeeld in Italië en "
                   "Spanje, en blijft de hele winter in West-Afrika hangen.",
             weetje="Italiaanse onderzoekers gaven gierzwaluwen en vale gierzwaluwen uit hun "
                    "kolonies een logger. De gewone gierzwaluwen deden de Sahel aan tijdens de trek en "
                    "overwinterden in het zuidoosten van Afrika, net als de Nederlandse. De vale "
                    "gierzwaluwen bleven veel langer in de Sahel en schoven later in de winter op naar "
                    "het zuidoosten, tot in Kameroen en Nigeria. Die beweging volgde de regens, die van "
                    "oktober tot december van noord naar zuid trekken.\n\n"
                    "Een Zweeds-Italiaans team zocht het preciezer uit, met 21 vale gierzwaluwen. Ze "
                    "legden de verblijfplaatsen van elke vogel naast gegevens over regen en "
                    "plantengroei. De vogels verhuisden binnen Afrika twee tot vijf keer. Ze kwamen "
                    "gemiddeld twaalf dagen nadat de regen op een plek was opgehouden, en vertrokken "
                    "ongeveer twee weken nadat daar het droge seizoen was begonnen.\n\n"
                    "Ze zitten dus niet in de bui zelf, maar in het venster vlak erna, als het "
                    "landschap groen is en de insecten volop vliegen. Wordt het te droog, dan schuiven "
                    "ze een stuk op. De onderzoekers noemen het een upgrade van het leefgebied, keer "
                    "op keer.",
             bron=["klaassen2014", "boano2020", "norevik2019"]),
    35: dict(regio="sahel", live=AFRIKA,
             titel="Vijfenveertig dagen: hoe de gierzwaluw het doet tegenover nachtzwaluw en koekoek",
             tekst="Van Strijen naar Congo is geen weekje vliegen, maar ruim zes weken reizen. De "
                   "herfsttrek van de Nederlandse loggervogels duurde gemiddeld 45 dagen en 8.914 "
                   "kilometer: 22 vliegdagen en 23 pauzedagen. Op vliegdagen legden ze gemiddeld 420 "
                   "kilometer per dag af.\n\n"
                   "Is dat snel? Dat zie je pas als je ze vergelijkt met andere trekvogels die ook van "
                   "insecten leven en dezelfde reis maken.",
             weetje="Noord-Europese onderzoekers volgden drie soorten die in Noord-Europa broeden en "
                    "in Afrika overwinteren: de nachtzwaluw, de gierzwaluw en de koekoek. Nachtzwaluwen "
                    "en gierzwaluwen kregen een lichtlogger, koekoeken een satellietzender. Het is "
                    "lastig om deze vogels in Afrika gewoon te tellen, want daar vliegen soorten rond "
                    "die er bijna hetzelfde uitzien.\n\n"
                    "Alle drie overwinterden ze vooral in Centraal-Afrika, behalve een deel van de "
                    "gierzwaluwen, dat in West-Afrika bleef. Ze gebruikten onderweg grotendeels "
                    "dezelfde streken om bij te tanken, in dezelfde seizoenen. Maar de gierzwaluw was "
                    "het beweeglijkst: hij zat korter op stopplaatsen en langer in zijn wintergebied, en "
                    "sommige gierzwaluwen trokken in de loop van de winter steeds verder naar het "
                    "oosten. De nachtzwaluw ging in het voorjaar even snel als in het najaar; bij "
                    "gierzwaluw en koekoek ging de terugreis sneller.\n\n"
                    "Dat past bij wat de Nederlandse loggers laten zien: in het voorjaar ging het "
                    "gemiddeld 782 kilometer per vliegdag, tegen 420 in het najaar. In het najaar "
                    "wacht er geen nest. Dan is er tijd voor een omweg, een pauze, en een flinke maaltijd "
                    "onderweg.",
             bron=["klaassen2014", "jacobsen2017"]),
    # ---------------------------------------------------------------- Congo, najaar
    36: dict(regio="congo", live=AFRIKA,
             titel="Aangekomen in Congo, en een jonge gierzwaluw die negentien maanden niet landde",
             tekst="Rond deze tijd bereiken de meeste het Congobekken: het grootste regenwoud van "
                   "Afrika, en voor een paar maanden hun adres. Gemiddeld kwamen de Nederlandse "
                   "loggervogels op 6 september aan. De vroegste was er al op 8 augustus, de laatste "
                   "pas op 14 oktober.\n\n"
                   "'Aangekomen' betekent bij een gierzwaluw niet dat hij ergens gaat zitten. Dat de "
                   "volwassen vogels tien maanden in de lucht blijven, was al bekend. Hoe lang een "
                   "jonge vogel dat volhoudt, is pas onlangs gemeten.",
             weetje="Een internationaal team gaf een jonge, nog niet broedende gierzwaluw een logger "
                    "met meerdere sensoren, die onder meer de vlieghoogte vastlegt. Die vogel "
                    "werd negentien maanden aan één stuk gevolgd, en al die tijd zat hij in de lucht. "
                    "Jonge gierzwaluwen broeden pas na een paar jaar. Tot die tijd hebben ze geen nest "
                    "om op te slapen, dus blijven ze gewoon vliegen, ook in de Europese zomer.\n\n"
                    "Opvallend: de jonge vogel deed het grotendeels net als de volwassen vogels. Zijn "
                    "trekroutes, zijn stopplaatsen en de hoogtes waarop hij vloog leken sterk op die van "
                    "volwassen gierzwaluwen. De onderzoekers weten niet of dat aangeboren is of geleerd "
                    "in die lange jeugd. Ook zijn vlieggedrag 's nachts werd, net als bij volwassen "
                    "vogels buiten de broedtijd, gestuurd door het maanlicht.\n\n"
                    "In de broedtijd week hij daar wel van af. De onderzoekers denken aan de "
                    "lichtgloed boven steden en dorpen, die de nacht minder donker maakt. Daarover "
                    "binnenkort meer.",
             bron=["klaassen2014", "kearsley2025", "hedenstrom2016"]),
    37: dict(regio="congo", live=AFRIKA,
             titel="Regen is eten: thermiekbellen vol luchtplankton",
             tekst="Waarom juist hier? Om dezelfde reden als altijd: eten. Het Congobekken ligt in de "
                   "zone rond de evenaar waar de passaatwinden van noord en zuid samenkomen. De lucht "
                   "stijgt er op, er vormen zich wolken en er valt veel regen. Na zo'n bui vliegen er "
                   "massaal insecten uit, zoals zwermende termieten en mieren.\n\n"
                   "Maar ook als het droog is, weet een gierzwaluw waar hij moet zijn. Hij zoekt de "
                   "plekken waar de lucht zelf het eten bij elkaar brengt.",
             weetje="In het Belgische vogeltijdschrift Aves beschreef Philippe Vandevondele in 2026 hoe "
                    "gierzwaluwen boven open akkerland gericht in thermiekbellen jagen. Een thermiekbel is een kolom warme lucht die "
                    "opstijgt van een zonbeschenen akker. Die lucht neemt kleine insecten mee van de "
                    "planten omhoog, zodat ze in de kolom geconcentreerd raken. Voor een gierzwaluw is "
                    "dat een tijdelijk buffet.\n\n"
                    "In de tropen werkt dat op grotere schaal. Opstijgende lucht boven een warm "
                    "landschap of onder een onweersbui tilt alles wat klein en licht is de hoogte in: "
                    "vliegjes, muggen, vliegende mieren, zelfs spinnetjes aan een draadje. Samen heet "
                    "dat luchtplankton.\n\n"
                    "Hoe een gierzwaluw zo'n rijke plek vindt en vasthoudt, daarover meer in november. "
                    "Maar de kern is simpel: waar de lucht omhoog gaat, gaat het eten mee, en daar "
                    "hangt de gierzwaluw.",
             bron=["vandevondele2026", "wiki", "plankton"]),
    38: dict(regio="congo", live=AFRIKA,
             titel="214 dagen Afrika: langer weg dan thuis, maar het broedsucces valt in de lente",
             tekst="Het Congobekken is een basiskamp, geen eindbestemming. Ze zitten er, ze gaan weg, "
                   "ze komen terug. De Nederlandse loggervogels brachten er gemiddeld 97 dagen door. "
                   "Hun hele winter in Afrika duurde gemiddeld 214 dagen, ruim zeven maanden.\n\n"
                   "Bij ons zijn ze nog geen drie maanden. Dan is de vraag logisch: hoe belangrijk "
                   "is Afrika voor hoe het in jouw kasten gaat?",
             weetje="Italiaanse onderzoekers hebben daar een lange reeks gegevens voor. "
                    "In vier kolonies in Noord-Italië volgden ze van 1983 tot en met 2020 de "
                    "gierzwaluwnesten: 5.486 broedpogingen in 38 jaar. Ze legden de legdatum en het "
                    "broedsucces naast het weer in de Italiaanse lente, en naast het klimaat in het "
                    "Afrikaanse wintergebied, gemeten met de El Niño-index en de Noord-Atlantische "
                    "Oscillatie.\n\n"
                    "De uitkomst was helder. In warmere voorjaren legden de gierzwaluwen hun eieren "
                    "eerder, en vroege legsels hadden meer succes. Van de Afrikaanse winter zagen ze "
                    "geen effect op de legdatum of het broedsucces.\n\n"
                    "Afrika telt wel mee, maar op een andere manier. Eerder onderzoek in dezelfde "
                    "streek liet zien dat het winterweer bepaalt hoeveel vogels het jaar overleven. "
                    "Kort gezegd: Afrika beslist wie er terugkomt, de lente bij ons beslist hoe het "
                    "broeden gaat. De onderzoekers pleiten er daarom voor om altijd het hele jaar van "
                    "de vogel te bekijken.",
             bron=["klaassen2014", "cucco2025", "boano2020"]),
    39: dict(regio="congo", live=AFRIKA,
             titel="Weervlucht: wat een koude, natte zomerdag met een gierzwaluw doet",
             tekst="Weet je nog, die koude, natte dagen afgelopen zomer? Voor een gierzwaluw is dat "
                   "geen kleinigheid. Bij slecht weer vliegen er nauwelijks insecten, en dan kost "
                   "vliegen meer energie dan het oplevert.\n\n"
                   "Gierzwaluwen hebben daar twee antwoorden op: weggaan of stilzitten. Welke ze kiezen, "
                   "hangt ervan af of ze een nest hebben.",
             weetje="Vogels zonder nestplaats, zoals de onvolwassen vogels, wijken bij slecht weer uit "
                    "naar streken met beter weer. Dat heet een weervlucht. Soms gaat het om flinke "
                    "afstanden: gierzwaluwen uit het westen van Schotland vliegen vermoedelijk naar het "
                    "Lough Neagh, een groot meer in Noord-Ierland, om er de 'Lough Neagh-vlieg' te eten, "
                    "een voedzaam insect dat daar in grote aantallen voorkomt. Bij slecht weer volgen gierzwaluwen ook graag "
                    "rivieren, omdat daar meer te halen is.\n\n"
                    "Broedvogels kunnen niet zomaar weg. Op dagen met slecht weer voeren ze hun jongen "
                    "minder vaak. En camerabeelden lieten iets verrassends zien: soms blijven de ouders "
                    "juist in de kast zitten. Zo besparen ze energie, in plaats van die te verspillen "
                    "aan zoeken in lege lucht. Lukt het dagenlang niet, dan gaan de jongen in "
                    "spaarstand: ze laten hun temperatuur zakken en kunnen zo een paar dagen zonder "
                    "voer.\n\n"
                    "Wie op een koude zomerdag de kasten stil ziet, hoeft dus niet meteen te schrikken. "
                    "Het kan heel goed betekenen dat de gierzwaluwen precies doen wat ze moeten doen: "
                    "wachten op beter weer.",
             bron=["weervlucht", "wiki", "wiki_nl", "torpor"]),
    40: dict(regio="congo", live=AFRIKA,
             titel="Licht uit: wat een verlichte Klaagmuur met gierzwaluwen doet",
             tekst="Een gierzwaluw is een dagvogel. Als het donker wordt, gaan de broedvogels in de "
                   "kast slapen. Maar wat gebeurt er als het niet meer donker wordt?\n\n"
                   "In Jeruzalem broedt een kolonie gierzwaluwen in de Klaagmuur, die de hele nacht "
                   "fel wordt verlicht. Israëlische onderzoekers zagen daar een kans om uit te zoeken "
                   "wat kunstlicht met gierzwaluwen doet.",
             weetje="Ze hingen geluidsrecorders op bij vier kolonies: de Klaagmuur en drie andere, "
                    "met geen, matig of vrij veel kunstlicht. Zo konden ze aan het geroep horen "
                    "wanneer de vogels actief waren.\n\n"
                    "Bij de kolonies met weinig licht werd het rond zonsondergang stil. Hoe feller de "
                    "verlichting, hoe later dat gebeurde. Bij de Klaagmuur werd het helemaal niet "
                    "stil: daar bleven de gierzwaluwen de hele nacht actief. De onderzoekers wijzen "
                    "erop dat dat gevolgen kan hebben voor hun gezondheid, hun broedcyclus en hun "
                    "overleving.\n\n"
                    "Het speelt niet alleen bij extreme verlichting. De jonge gierzwaluw die negentien "
                    "maanden werd gevolgd, vloog buiten de broedtijd volgens een ritme dat door het "
                    "maanlicht werd gestuurd. In de broedtijd week hij daarvan af, en de onderzoekers "
                    "denken aan de lichtgloed die steden en dorpen 's nachts de lucht in sturen.\n\n"
                    "Voor thuis is de les eenvoudig: een felle buitenlamp die 's nachts op de kasten "
                    "schijnt, kan beter uit of naar beneden gericht. Een gierzwaluw heeft zijn nachtrust "
                    "nodig, hij moet de volgende dag weer honderden insecten vangen.",
             bron=["amichai2019", "kearsley2025"]),
    41: dict(regio="congo", live=AFRIKA,
             titel="Wie zit er nog meer? Gierzwaluwen uit Beijing, die 30.000 kilometer per jaar vliegen",
             tekst="Of gierzwaluwen uit heel Europa in Afrika door elkaar zitten, was lang een open "
                   "vraag. Met ringen kwam je daar niet achter: ringterugmeldingen uit Afrika zijn "
                   "zeldzaam. Pas loggers lieten zien dat Nederlandse en Zweedse vogels grotendeels in "
                   "dezelfde gebieden overwinteren.\n\n"
                   "Maar de gierzwaluw broedt niet alleen in Europa. Hij komt voor tot in China, waar "
                   "een eigen ondersoort leeft: de Beijing-gierzwaluw. Waar die de winter doorbrengt, "
                   "was tot voor kort een raadsel.",
             weetje="Chinese onderzoekers gaven van 2014 tot en met 2018 gierzwaluwen uit Beijing een "
                    "lichtlogger, en kregen van 25 vogels een volledig jaar terug. Die bleken naar het "
                    "zuidwesten van Afrika te vliegen, naar halfdroge streken. Heen en terug is dat "
                    "zo'n 30.000 kilometer per jaar. De Nederlandse vogels komen op ongeveer 17.800.\n\n"
                    "Hun route was in het najaar 26 procent langer dan de kortste weg, in het voorjaar "
                    "15 procent. Dat is minder omweg dan bij de Nederlandse vogels, die in het najaar "
                    "zo'n 60 procent extra vliegen. Opvallend: de Beijing-gierzwaluwen volgden langs de "
                    "hele route droge streken, en zochten ook in Afrika drogere gebieden op dan de "
                    "Europese gierzwaluwen.\n\n"
                    "Wat ze eten, keken andere Chinese onderzoekers na met DNA uit uitgebraakte "
                    "voedselballetjes en uitwerpselen van geringde en opgevangen vogels. Ze vonden "
                    "insecten uit vijf groepen: vliegen en muggen, kevers, wantsen en bladluizen, "
                    "vliesvleugeligen zoals mieren en wespen, en vlinders. Volwassen vogels en jongen "
                    "aten duidelijk verschillend.\n\n"
                    "Echte buren in Afrika zijn het dus niet: de Beijing-gierzwaluwen zitten in de "
                    "drogere streken in het zuidwesten, de onze rond het natte zuidoosten. Dezelfde "
                    "soort, twee heel verschillende winters.",
             bron=["klaassen2014", "akesson2012", "zhao2022", "wang2025"]),
    42: dict(regio="congo", live=AFRIKA,
             titel="De eersten gaan alweer: rusteloos rondtrekken binnen Afrika",
             tekst="Half oktober vertrekken de eerste vogels uit Congo naar het zuidoosten. Stilzitten "
                   "is niet hun ding. Een gevolgde vogel uit Noordhorn vertrok op 13 oktober en kwam "
                   "pas op 2 februari terug in het Congobekken.\n\n"
                   "Dat rondtrekken binnen het wintergebied blijkt bij gierzwaluwen eerder regel dan "
                   "uitzondering. Een nieuwe studie uit Israël laat zien hoe ver dat kan gaan.",
             weetje="Onderzoekers volgden met lichtloggers drie soorten gierzwaluwen die in Israël "
                    "broeden: de gewone gierzwaluw, de vale gierzwaluw en de alpengierzwaluw. De drie "
                    "soorten verschilden sterk in hoe ze de winter doorbrachten.\n\n"
                    "De gewone gierzwaluwen hadden de kortste broedtijd van de drie, al was die nog "
                    "langer dan bij gierzwaluwen verder naar het noorden. In Afrika verschilden ze "
                    "onderling sterk: sommige vogels legden binnen hun winterverblijf meer dan 10.000 "
                    "kilometer af. De vale gierzwaluwen trokken in de winter van de centrale Sahel "
                    "naar het oosten, een patroon dat nog niet eerder was beschreven, en pauzeerden in "
                    "het voorjaar lang aan de oostkust van de Rode Zee. De alpengierzwaluwen bleven "
                    "juist op één plek, al was hun winter kort: ze bleven veel langer in hun "
                    "broedgebied.\n\n"
                    "Ook bij Noord-Europese gierzwaluwen trokken sommige vogels in de loop van de winter "
                    "steeds verder naar het oosten, terwijl andere de hele winter in West-Afrika "
                    "bleven. Er is dus niet één winterplan. Elke gierzwaluw lijkt zijn eigen route door "
                    "Afrika te hebben, en die volgt hij jaar na jaar.",
             bron=["klaassen2014", "bloche2025", "jacobsen2017", "wellbrock2017"]),
    43: dict(regio="congo", live=AFRIKA,
             titel="Op naar Malawi, en waarom een gierzwaluw vrij lijkt van vogelmalaria",
             tekst="Eind oktober vertrekt het gros naar het zuidoosten van Afrika. Gemiddeld "
                   "verlieten de Nederlandse vogels het Congobekken rond 30 oktober, de vroegste al op "
                   "27 september. Bestemming: vooral Malawi en Mozambique.\n\n"
                   "Afrika staat bekend om malaria, en ook vogels kunnen een vorm van malaria krijgen. "
                   "Bij veel zangvogels komen zulke bloedparasieten veel voor; ze worden overgebracht "
                   "door stekende insecten. Hoe zit dat bij een vogel die het "
                   "halve jaar in de tropen doorbrengt?",
             weetje="Onderzoekers zochten met DNA-technieken naar bloedparasieten in drie Europese "
                    "soorten gierzwaluwen: de gewone gierzwaluw, de vale gierzwaluw en de "
                    "alpengierzwaluw. Ze keken ook naar hun luisvliegen. Dat zijn platte, bloedzuigende "
                    "vliegen die in gierzwaluwnesten leven, en de meest voor de hand liggende weg "
                    "waarlangs een gierzwaluw besmet zou kunnen raken. Ze vonden geen bloedparasieten. "
                    "Dat past bij wat er al bekend was: bij Europese gierzwaluwen is vogelmalaria "
                    "nooit aangetroffen.\n\n"
                    "Helemaal vrij van ziektes zijn gierzwaluwen niet. Duitse dierenartsen "
                    "beschreven in 2026 vier jonge gierzwaluwen van een maand oud met wratachtige "
                    "plekken op de vleugels, veroorzaakt door een pokkenvirus. Twee herstelden en "
                    "konden na handopfok weer vrijgelaten worden; de twee andere moesten worden "
                    "ingeslapen, omdat de groeiplekken van hun slagpennen te zwaar beschadigd waren. "
                    "Voor zover bekend is het de eerste beschrijving van dit virus bij gierzwaluwen. Een jaar eerder vonden ze bij een "
                    "jonge gierzwaluw in een opvangcentrum misvormde veren door een circovirus, "
                    "mogelijk opgelopen van andere vogels in de opvang.\n\n"
                    "Opvangcentra in Duitsland vangen elke zomer honderden jonge gierzwaluwen op. Juist "
                    "daar komen ze in contact met andere vogelsoorten, en dus met ziektes die ze in "
                    "de lucht nooit zouden tegenkomen.",
             bron=["klaassen2014", "ilahiane2023", "legler2026", "legler2025"]),
    # ---------------------------------------------------------------- winterreis
    44: dict(regio="zo-afrika", live=AFRIKA,
             titel="Achter de regen aan: hoe je in de lucht een zwerm insecten vindt en vasthoudt",
             tekst="In het zuidoosten van Afrika begint rond deze tijd het regenseizoen. Dat ze daar "
                   "nu naartoe gaan, is waarschijnlijk geen toeval. Een gierzwaluw met een lichtlogger "
                   "trok in de winter mee met de zomerregens daar, en was eind januari terug in het "
                   "Congobekken.\n\n"
                   "Maar ook als je in de goede streek bent, moet je de insecten nog vinden. In een "
                   "lucht van kilometers hoog en breed zit het eten niet overal: het zit in "
                   "wolkjes en zwermen. Hoe zoek je die?",
             weetje="Franse onderzoekers analyseerden de vliegroutes van jagende gierzwaluwen. Dieren die "
                    "op de grond voedsel zoeken, zoals vogels die wormen pikken, doen op een rijke "
                    "plek vaak twee dingen: ze gaan langzamer lopen en ze maken meer bochten. Zo "
                    "blijven ze waar het eten zit. In het vak heet dat gebiedsgericht zoeken.\n\n"
                    "Gierzwaluwen doen dat ook, maar dan in een ruimte in plaats van op een vlak, en "
                    "vooral door bochten te maken. Een gierzwaluw kan niet zomaar langzaam vliegen: "
                    "onder een bepaalde snelheid valt hij uit de lucht. Dus houdt hij vaart, en draait "
                    "hij rondjes en lussen door het stuk lucht waar de insecten zitten.\n\n"
                    "Dat zie je terug als je in de zomer naar gierzwaluwen kijkt. Boven een plek waar "
                    "het goed is, blijven ze cirkelen en zwenken. Een gierzwaluw die rechtdoor vliegt, "
                    "is op weg ergens naartoe; een gierzwaluw die bochten draait, heeft iets "
                    "gevonden.",
             bron=["uct", "demargerie2018"]),
    45: dict(regio="zo-afrika", live=AFRIKA,
             titel="Luchtplankton, en waarom er steeds minder van is",
             tekst="Wat eten ze daar eigenlijk? Alles wat klein is en vliegt of zweeft. Hun menu heet "
                   "luchtplankton: vliegjes, muggen, kevertjes, vliegende mieren, en zelfs kleine "
                   "spinnetjes die met opstijgende warme lucht meewaaien.\n\n"
                   "Een gierzwaluw is daarmee volledig afhankelijk van insecten in de lucht. En juist "
                   "die zijn in Europa de laatste decennia flink afgenomen.",
             weetje="Een internationaal team rond de Deense bioloog Anders Pape Møller zette het op "
                    "een rij: in meer dan vijftien studies in gematigde streken was het aantal insecten "
                    "met 70 tot 80 procent afgenomen. Zelf telden ze vliegende insecten en luchtjagers "
                    "op een reeks plekken. Waar meer kunstmest en bestrijdingsmiddelen werden "
                    "gebruikt, waren er minder insecten, en ook minder boerenzwaluwen, huiszwaluwen en "
                    "gierzwaluwen.\n\n"
                    "Komen die middelen ook in de gierzwaluw zelf terecht? Duitse dierenartsen "
                    "onderzochten weefsel van 42 volwassen en 40 jonge gierzwaluwen uit de regio "
                    "Hannover, verzameld tussen 2016 en 2018. In de meeste vogels vonden ze resten van oude, "
                    "al lang verboden middelen, zoals een afbraakproduct van DDT, en daarnaast "
                    "PCB's. Volwassen vogels bevatten meer dan jongen, wat past bij opstapeling in "
                    "de loop van een leven. Maar alle gehaltes lagen ver onder de waarden waarbij vogels ziek "
                    "worden, en ook ver onder wat eerder in Italië werd gemeten.\n\n"
                    "Het grootste probleem lijkt dus niet vergiftiging, maar een lege lucht. Een "
                    "Britse studie vond geen verband tussen minder bladluizen en de achteruitgang van "
                    "gierzwaluwen, maar gierzwaluwen eten ook vooral grotere insecten. Wie in de tuin "
                    "rond de stal bloeiende planten laat staan en niet spuit, doet de gierzwaluw dus "
                    "een plezier.",
             bron=["plankton", "moller2021", "tiyawattanaroj2021", "finch2023", "romanowski2024"]),
    46: dict(regio="zo-afrika", live=AFRIKA,
             titel="288.000 kilometer per jaar: klopt dat wel? Even narekenen bij de koffie",
             tekst="Even rekenen bij de koffie. Een gierzwaluw vliegt naar schatting zo'n 288.000 "
                   "kilometer per jaar. Dat is ruim zeven keer om de aarde.\n\n"
                   "Het klinkt als een getal dat iemand ooit heeft verzonnen en dat sindsdien wordt "
                   "overgeschreven. Maar je kunt het narekenen met wat we inmiddels uit onderzoek "
                   "weten.",
             weetje="Begin bij de snelheid. Zweedse onderzoekers maten met snelle camera's dat "
                    "gierzwaluwen in hun gierende zomergroepjes gemiddeld zo'n 75 kilometer per uur "
                    "vliegen, ongeveer twee keer zo snel als tijdens de trek of 's nachts hoog in de "
                    "lucht. Hun gewone kruissnelheid ligt dus rond de 37 kilometer per uur.\n\n"
                    "Dan de tijd. Gierzwaluwen zijn buiten de broedtijd meer dan 99 procent van de tijd "
                    "in de lucht: tien maanden lang, dag en nacht.\n\n"
                    "Nu de som: 288.000 kilometer gedeeld door 365 dagen is 789 kilometer per dag. "
                    "Gedeeld door 24 uur is dat gemiddeld 33 kilometer per uur, dag en nacht. Dat "
                    "past verrassend goed bij een kruissnelheid van 37 kilometer per uur en een vogel "
                    "die bijna nooit stilzit.\n\n"
                    "Opvallend is hoe weinig daarvan de trek zelf is. Heen en terug naar Afrika is "
                    "voor de Nederlandse vogels zo'n 17.800 kilometer. De overige 270.000 kilometer is "
                    "gewoon dagelijks leven: jagen, rondhangen en 's nachts zweven op een paar "
                    "kilometer hoogte.",
             bron=["vv_afrika", "henningsson2010", "hedenstrom2016", "klaassen2014"]),
    47: dict(regio="zo-afrika", live=AFRIKA,
             titel="21 jaar, maar gemiddeld zes: hoe oud wordt een gierzwaluw?",
             tekst="Hoe oud wordt zo'n vogel? Ouder dan je denkt. De oudste bekende gierzwaluw kwam "
                   "uit Zwitserland en werd 21 jaar. Met 288.000 kilometer per jaar is dat ruwweg "
                   "zes miljoen kilometer: bijna acht keer naar de maan en terug.\n\n"
                   "Dat is een record. De gemiddelde gierzwaluw wordt ongeveer zes jaar, wat voor "
                   "een vogel van 46 gram nog steeds erg oud is.",
             weetje="Gierzwaluwen kiezen voor een trage strategie: weinig jongen per jaar, goed "
                    "verzorgd in een veilige holte, en zelf lang leven. Ze broeden pas als ze een paar jaar oud zijn. "
                    "Vanaf hun tweede jaar kunnen ze een nestplek bezetten, en de jonge vogels geven "
                    "aan elkaar door waar de goede plekken zitten.\n\n"
                    "Hoeveel volwassen gierzwaluwen een jaar overleven, is met ringen gemeten. In "
                    "Italië was dat meer dan 71 procent, met flinke verschillen tussen jaren: van "
                    "elke tien volwassen vogels zijn er na een jaar ruim zeven over. In Groot-"
                    "Brittannië is de overleving van volwassen vogels al tientallen jaren stabiel. Wat "
                    "daar wel achteruit is gegaan, is de overleving van jonge vogels in hun eerste "
                    "jaar, deels door nattere zomers.\n\n"
                    "Dat maakt het eerste jaar de gevaarlijkste periode. Wie als jonge gierzwaluw de "
                    "eerste trek naar Afrika en terug overleeft, heeft goede kans om oud te worden. "
                    "Een gierzwaluw die zes jaar oud wordt, heeft zo'n 1,7 miljoen kilometer gevlogen: "
                    "ruim twee keer naar de maan en terug.",
             bron=["oudste", "vv_afrika", "wiki_nl", "boano2020", "finch2023"]),
    48: dict(regio="zo-afrika", live=AFRIKA,
             titel="Het nest: 94 procent komt terug naar precies dezelfde kast",
             tekst="Een gierzwaluwnest is geen bouwwerk. Het is een rommelig kommetje van hooi, "
                   "veertjes, haren en zaadpluis, aan elkaar geplakt met speeksel. Modder gebruiken ze "
                   "niet; dat doet de huiszwaluw.\n\n"
                   "Toch is dat slordige kommetje goud waard. Hoe trouw gierzwaluwen aan hun nest "
                   "zijn, is dit jaar gepubliceerd op basis van vijftien jaar metingen.",
             weetje="Britse onderzoekers volgden van 2010 tot en met 2024 een kolonie in nestkasten "
                    "en vingen de broedvogels jaar na jaar. Van de broedgevallen waarbij een vogel in "
                    "meerdere jaren werd gevangen, gebruikte 94,5 procent weer een nestplek die hij "
                    "eerder had gebruikt. Leeftijd en eerder broedsucces maakten daarbij niet uit; "
                    "alleen in drukke kolonies was de trouw lager.\n\n"
                    "Met de partner lag het subtieler. Over de hele periode bleef 59 procent bij "
                    "dezelfde partner. Maar van de paren waarvan beide vogels het volgende jaar weer "
                    "terug waren, bleef 94,5 procent bij elkaar; maar 5,5 procent 'scheidde'. "
                    "Partnerwissels komen dus vooral doordat een van de twee niet terugkomt.\n\n"
                    "In Poznań, in Polen, keken onderzoekers welke gebouwen gierzwaluwen kiezen. In de "
                    "oude binnenstad vonden ze 387 nesten. De vogels kozen vooral hogere gebouwen van "
                    "voor 1939, en meden plekken met veel groen en druk verkeer. De grootste groepjes "
                    "zaten op gebouwen die de afgelopen tien jaar niet waren geïsoleerd, ook als die in "
                    "de volle zon stonden.\n\n"
                    "Voor een vogel die zo trouw is aan zijn plek, is een verdwenen nest een groot "
                    "probleem. De Britse onderzoekers zagen wel dat vogels na verlies van hun nest "
                    "soms vlakbij een nieuwe plek vonden. Een kast in de buurt kan dus het verschil "
                    "maken.",
             bron=["fiche", "bell2026", "takacs2024"]),
    49: dict(regio="zo-afrika", live=AFRIKA,
             titel="Dubbelgangers: lookalikes in Afrika, en kruisingen met de vale gierzwaluw",
             tekst="In het zuidoosten van Afrika vliegen in deze tijd allerlei soorten gierzwaluwen "
                   "door elkaar. Een donkere gierzwaluw hoog in de lucht is daar niet vanzelf een van "
                   "de onze: er vliegen soorten die er bijna precies hetzelfde uitzien, zoals de "
                   "Kaapse gierzwaluw.\n\n"
                   "Dat maakt het tellen van onze gierzwaluwen in Afrika lastig. Zonder logger weet je "
                   "vaak niet eens zeker welke soort je ziet.",
             weetje="Hoe lastig, liet een vondst in Mozambique zien. In 2021 beschreven vogelaars "
                    "daar de eerste Forbes-Watsons gierzwaluw voor zuidelijk Afrika, 1.700 kilometer zuidelijker dan ooit buiten de broedtijd gemeld. Ze "
                    "konden hem alleen met zekerheid herkennen aan zijn roep: met geluidsopnames "
                    "lieten ze zien dat die verschilt van alle zeven soorten waarmee hij te verwarren "
                    "is. Op het oog is hij het makkelijkst te verwarren met de gewone gierzwaluw.\n\n"
                    "Soms is het verschil nog kleiner. Op Corsica broeden gierzwaluwen en vale "
                    "gierzwaluwen in de stad Bastia vlak naast elkaar. Onderzoekers bekeken hun "
                    "DNA en vonden kruisingen tussen de twee soorten, zowel "
                    "recente als vogels met verre gemengde voorouders. Vooral bij vale gierzwaluwen "
                    "zat gierzwaluw-DNA, en dat speelde niet alleen in Bastia. Kruisingen gebeuren "
                    "dus vaker dan gedacht; in de literatuur was maar één gemengd paar beschreven.\n\n"
                    "En mannetje en vrouwtje? Die zien er bij de gierzwaluw hetzelfde uit. Maar "
                    "Nederlandse metingen lieten zien dat mannetjes een iets diepere staartvork hebben. "
                    "Dat wijst op een beetje mannelijk vertoon, al zitten de mannetjes juist dichter "
                    "bij de ideale vorm voor zo zuinig mogelijk vliegen dan de vrouwtjes.",
             bron=["klaassen2014", "marais2021", "cibois2022", "jukema2023"]),
    50: dict(regio="zo-afrika", live=AFRIKA,
             titel="Navigeren zonder gps: hoe een lichtmetertje van 0,7 gram hun route verraadde",
             tekst="Dat we zo zeker weten dat je gierzwaluwen nu rond Malawi zitten, is nog niet "
                   "zo lang zo. Van de bijna 23.000 gierzwaluwen die tussen 1911 en 2011 in "
                   "Nederland een ring kregen, werden er maar vier ooit teruggemeld ten zuiden van de "
                   "Sahara: één in de Centraal-Afrikaanse Republiek, één in Congo en twee in Malawi. "
                   "Waar ze de winter doorbrachten, was grotendeels giswerk.\n\n"
                   "En dat is meer dan nieuwsgierigheid. In Groot-Brittannië ging het aantal "
                   "gierzwaluwen tussen 1995 en 2017 met 57 procent achteruit, in Denemarken sinds "
                   "1980 met een derde. "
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
                    "gebruiken de zon, de sterren en het aardmagnetisch veld als kompas. Wel is "
                    "duidelijk dat elke gierzwaluw een vaste eigen kaart lijkt te hebben: een Duitse "
                    "studie die dezelfde vogels meerdere jaren volgde, zag dat ze jaar na jaar dezelfde "
                    "route en hetzelfde wintergebied kozen. En een jonge gierzwaluw die "
                    "negentien maanden aan één stuk werd gevolgd, vloog al grotendeels dezelfde "
                    "routes, stopplaatsen en hoogtes als volwassen vogels. Of die kaart aangeboren is "
                    "of geleerd, is een van de mooiste open vragen.",
             bron=["klaassen2014", "akesson2012", "finch2023", "wellbrock2017", "kearsley2025"]),
    51: dict(regio="zo-afrika", live=AFRIKA,
             titel="Waarom geen live stip? Het kan bijna: een zender die via het internet praat",
             tekst="Eerlijk is eerlijk: niemand weet waar jouw gierzwaluwen nu precies zitten. Deze "
                   "krant laat zien waar ze gemiddeld zitten, op basis van vogels die een logger "
                   "droegen. Het weer van die plek is wel echt van deze week.\n\n"
                   "Een lichtlogger is geen zender. Hij meet een jaar lang het licht en bewaart dat. "
                   "Pas als de vogel een jaar later bij zijn kolonie wordt teruggevangen, kun je de "
                   "route uitlezen. Maar er wordt gewerkt aan iets beters.",
             weetje="In 2024 probeerden Italiaanse onderzoekers voor het eerst zenders van 1,2 gram "
                    "die hun positie doorsturen via een netwerk voor het internet der dingen, het "
                    "soort netwerk waarmee ook slimme meters en containers hun gegevens doorgeven. Ze "
                    "lijmden de zendertjes op de rugveren van vijf broedvogels, zodat ze er bij de rui "
                    "vanzelf weer afvallen. Je hoeft de vogel dus niet terug te vangen.\n\n"
                    "Het werkte, maar kort: de zenders gaven 3 tot 25 dagen signaal. Eén vogel vertrok "
                    "meteen op trek en was te volgen tot in Zuid-Spanje. Daar stopte het: het netwerk "
                    "werkt vrijwel alleen op het Europese vasteland. De onderzoekers zien er wel een "
                    "manier in om het publiek mee te laten kijken, via een app op de telefoon.\n\n"
                    "En hindert al die techniek de vogels niet? Begin maart stond hier dat loggers in "
                    "sommige kolonies de overleving verlaagden. Een Duitse studie met 85 gezenderde "
                    "gierzwaluwen, waarvan een deel meerdere jaren achter elkaar een logger droeg, vond "
                    "juist geen effect: ze kwamen even vaak terug, legden even veel eieren en brachten "
                    "even veel jongen groot. Ze kwamen zelfs eerder terug dan vogels zonder logger.\n\n"
                    "Tot er een zender is die licht genoeg is en ook in Afrika bereik heeft, blijft het "
                    "dus bij een gemiddelde stip.",
             bron=["uct", "morganti2024", "morganti2018", "wellbrock2022b"]),
    52: dict(regio="zo-afrika", live=AFRIKA,
             titel="Kerst in de regentijd, en een raadsel uit de zomer dat in Afrika nog groter blijkt",
             tekst="De stip staat zo ver van Strijen als hij het hele jaar komt: in het zuidoosten van "
                   "Afrika, hemelsbreed bijna 8.000 kilometer van de stal. Daar is het hoogzomer en "
                   "regentijd. Malawi ligt een uur voor op Nederland, en met kerst komt de zon er rond "
                   "kwart over vijf op: kwart over vier bij ons.\n\n"
                   "Weet je nog, de schemerklimmers uit juli? Gierzwaluwen die bij zonsondergang en "
                   "zonsopkomst recht omhoog de lucht in gaan. Dat doen ze niet alleen boven Strijen. "
                   "Bij hun grote neef, de Alpengierzwaluw, is een heel jaar bijgehouden wanneer ze "
                   "klimmen, en daaruit blijkt dat de winter in Afrika juist het klimseizoen is.",
             weetje="Onderzoekers gaven 34 Alpengierzwaluwen uit vier verschillende populaties een "
                    "meetkastje mee dat het hele jaar bijhoudt hoe hoog ze vliegen en hoe hard ze met hun"
                    " vleugels slaan. De schemerklim zagen ze het hele jaar door, geregeld tot enkele "
                    "honderden meters hoog. Maar niet overal even vaak. In het Afrikaanse winterverblijf "
                    "klommen de vogels twee keer zo vaak als in de rest van het jaar, en ook het hoogst. "
                    "Op de trek zat het ertussenin; broedende vogels klommen het minst. De ochtendklim "
                    "kwam twee keer zo vaak voor als de avondklim, vooral als het weer een etmaal lang "
                    "stabiel bleef.\n\n"
                    "Voor de navigatietheorie uit juli is dat een tegenvaller. De onderzoekers vonden "
                    "geen overtuigend bewijs dat de klim nodig is om kompas en herkenningspunten bij te "
                    "stellen. Wel zagen ze dat de vogels in de schemering sowieso drukker vliegen, ook "
                    "gewoon horizontaal. Hun eigen idee: de klim is misschien vooral iets sociaals, iets "
                    "wat de leden van een groep samen doen. Dat past bij de groepjes die Zweedse "
                    "onderzoekers bij de avondklim van gewone gierzwaluwen zagen.\n\n"
                    "Met het maanlicht, dat 's nachts mede bepaalt hoe hoog gierzwaluwen vliegen, heeft "
                    "de klim weinig te maken. In 2023 legden onderzoekers loggergegevens van gewone, vale"
                    " en Alpengierzwaluwen naast elkaar: de reactie op maanlicht en de schemerklim hingen"
                    " maar zwak samen. Twee aparte gewoontes dus, en van geen van beide weten we precies "
                    "waarom.\n\n"
                    "Mocht je met kerst om kwart over vier wakker liggen: dan komt boven Malawi de zon "
                    "op, en gaan daar misschien net een paar gierzwaluwen de lucht in.",
             bron=["meier2018", "nilsson2019", "dokter2013", "hufkens2023"]),
    53: dict(regio="zo-afrika", live=AFRIKA,
             titel="Het jaar rond: vier datums, en een Italiaan die ruim tweehonderd jaar geleden al gierzwaluwen bestudeerde",
             tekst="Het vuurwerk van oud en nieuw missen ze, bijna 8.000 kilometer verderop. Voor in "
                   "de agenda, de gemiddelden van de Nederlandse loggervogels: rond 23 februari terug "
                   "in Congo, rond 8 april vertrek naar het noorden, rond 8 mei in Nederland en rond "
                   "23 juli weer weg.\n\n"
                   "Het zijn gemiddelden van een handvol vogels. Jouw eerste kan er zomaar een week "
                   "naast zitten. Dat is geen fout, dat is biologie. En die datums schuiven.",
             weetje="Gierzwaluwen bestuderen is geen nieuwe hobby. De Italiaanse "
                    "bioloog Lazzaro Spallanzani (1729-1799) schreef vijf uitgebreide verhandelingen "
                    "over zwaluwen en gierzwaluwen, vol waarnemingen en voorspellingen die later "
                    "uitkwamen. Ze zijn pas in 2024, na 227 jaar, in het Engels vertaald.\n\n"
                    "Moderne liefhebbers doen het met camera's. In Givatayim, in Israël, volgden "
                    "onderzoekers van 2015 tot en met 2023 met camera's in nestkasten wanneer de "
                    "gierzwaluwen terugkwamen. In negen jaar kwamen ze 16 dagen eerder. Hoe eerder de "
                    "eerste vogel er was, hoe eerder ook de eieren, de jongen en het uitvliegen. Met "
                    "de temperatuur in het vroege voorjaar daar hing het niet samen; de oorzaak ligt "
                    "misschien elders, onderweg of in Afrika.\n\n"
                    "Dezelfde onderzoekers maakten in mei 2021 iets mee wat je niemand toewenst: er "
                    "werden raketten op Israëlische steden afgevuurd. In twee nesten zagen ze dat de "
                    "gierzwaluwen bij de eerste knal wakker schrokken. Een ouder ging daarop zijn jong voeren, een andere "
                    "probeerde tegen de wand op te klimmen. Maar geen van beide nesten werd verlaten. Een "
                    "knal is schrikken, geen ramp.\n\n"
                    "Het vuurwerk boven Strijen horen ze dus niet, en zouden ze vermoedelijk ook wel "
                    "overleven. Over vier maanden zijn ze terug. Schrijf maar op wanneer de eerste boven "
                    "de stal giert.",
             bron=["klaassen2014", "ferri2024", "hahn2024", "hahn2021"]),
}

# De allereerste editie (zondag 27 december 2026) krijgt deze tekst, wat de week ook is.
EERSTE = dict(
    titel="Welkom bij Pete's Gierpost: kerst op 8.000 kilometer van de stal",
    tekst="Vanaf vandaag krijg je elke zondag om negen uur bericht over waar je gierzwaluwen "
          "ongeveer zitten. Nu, met kerst, zijn ze verder van Strijen dan op enig ander moment "
          "van het jaar: rond Malawi en Mozambique, hemelsbreed bijna 8.000 kilometer van de "
          "stal. Daar is het zomer en regentijd, en voor een vogel die van vliegende insecten "
          "leeft is dat precies goed.\n\n"
          "Elke week schuift de stip op het kaartje een stukje op, met het weer van die plek, "
          "een foto, een weetje en een tip voor thuis. Voor in de agenda, de gemiddelden van de"
          " Nederlandse vogels die een logger droegen: rond 23 februari terug in het "
          "Congobekken, rond 8 april vertrek naar het noorden, rond 8 mei boven Strijen en rond"
          " 23 juli weer weg.",
    weetje="Hoe weten we dat ze nu juist daar zitten? Van gierzwaluwen uit Nederlandse kolonies "
           "die een lichtmetertje meedroegen. In 2020 werden de gegevens van vijftien van die "
           "vogels, uit twee kolonies, voor een masterscriptie aan de universiteit van Lund "
           "opnieuw doorgerekend, met twee verschillende methodes. Beide kwamen uit op dezelfde "
           "route, hetzelfde tijdschema en dezelfde vaste pleisterplaatsen. Elke vogel gebruikte"
           " in de winter meerdere gebieden, maar drie sprongen eruit: het Congobekken, de kust "
           "van het noordoosten van Mozambique en de omgeving van het Malawimeer.\n\n"
           "De routes werden ook naast satellietbeelden gelegd die om de zestien dagen laten "
           "zien hoe groen het landschap is. De gierzwaluwen volgden grotendeels het groen, en "
           "daarmee het seizoen ter plekke. Toch leken ze ook een ingebouwd schema en vaste "
           "winteradressen te hebben. Een beetje plannen, een beetje improviseren.\n\n"
           "En dan de kerstnacht: die viel dit jaar vrijwel samen met volle maan, en dat maakt "
           "voor een gierzwaluw uit. In 2023 legden onderzoekers de gegevens van loggers op "
           "gewone, vale en Alpengierzwaluwen naast de hoeveelheid maanlicht. Bij de gewone en "
           "de vale gierzwaluw gold: hoe feller de maan, hoe hoger ze vlogen. Bij de "
           "Alpengierzwaluw zagen ze dat niet. Hun vermoeden: insecten reageren op licht en "
           "verdelen zich anders over de hoogte, en de gierzwaluwen gaan mee.\n\n"
           "Hoe ver dat kan gaan, bleek bij de zwarte gierzwaluw, een verre Amerikaanse verwant."
           " Rond volle maan klommen die vogels 's nachts geregeld naar gemiddeld 2.000 meter, "
           "soms meer dan 4.000. Toen er een maansverduistering kwam, daalden ze allemaal "
           "tegelijk: duidelijker bewijs dat het om het maanlicht draait, krijg je niet. Omdat "
           "ze in maanlichtnachten ook drukker vlogen, denken de onderzoekers dat ze daarboven "
           "op jacht waren, al kan het ook zijn dat ze zo vijanden ontliepen.\n\n"
           "Terwijl jij in de kerstnacht sliep, vlogen jouw gierzwaluwen boven Malawi dus "
           "misschien een flink stuk hoger dan in een donkere nacht. Wie weet zaten de jongen "
           "uit jouw kast van afgelopen juni er ook tussen.",
    bron=["chen2020", "hufkens2023", "hedenstrom2022", "klaassen2014"],
)

assert sorted(EDITIES) == list(range(1, 54)), "er moet voor elke ISO-week (1-53) een editie zijn"
