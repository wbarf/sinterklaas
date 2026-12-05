import widgets as W
from common import person_page

POEM = """Lieve Fennemijn,

De Sint moest dit jaar even zoeken,
En bladerde door zijn grote boeken.
Want Fennemijn woont niet meer dicht bij haar vorige huis,
Maar voelt zich in Sydney steeds meer thuis.

Al zitten we allemaal helemaal aan de andere kant van de wereld dit jaar,
Ook voor jou heeft Sint een gedichtje klaar.

Helemaal in Australië voor een nieuw avontuur,
Met een flink tijdsverschil van heel wat uur.
Een plekje op Pitt Street in de grote stad,
En in je vrije tijd natuurlijk lekker op pad.

Met je pathway ben je druk in de weer,
Maar ook buiten de lessen ontdek je steeds meer.
Van mooie stranden tot een gezellig café,
Je neemt je nieuwsgierigheid overal mee.

Uit eten gaan vergt soms wat extra beleid,
Want gluten vermijden blijft een strijd.
De menukaart wordt grondig bestudeerd,
Voordat er iets verkeerds wordt geserveerd.

Terwijl wij hier bibberen van de winterkou,
Schijnt in Australië de zomerzon voor jou.
Geen dikke jas, handschoenen of een sjaal,
Maar Sinterklaas vieren in de zon, heel speciaal.

Wie dit gedicht heeft geschreven blijft nog even geheim,
Maar lang zal het niet duren voordat we weer samen zijn.
Met kerst zijn we in Amerika bij elkaar,
En vieren we samen het einde van dit jaar.
Maar misschien zie je mij in Nederland al gauw,
Wie weet, dat verklap ik natuurlijk niet aan jou.

Liefs, Sint en Piet"""

GIFTS = [
    dict(key="labels", emoji="🏷️", widget=W.LABELS, image="images/labels.jpg", badge="12×",
         instruction="Tik op de labels om ze los te maken.",
         title="Cadeaulabels van Nijntje", text="Twaalf labels met Nijntje en Boris, voor al je volgende cadeautjes. Je kunt ze ook als slinger ophangen."),
    dict(key="stickers", emoji="🐈‍⬛", widget=W.STICKERS, image="images/stickers.jpg", badge="2×",
         instruction="Tik op de tompouce om stickers te plakken.",
         title="Stickers van Siepie", text="Twee vellen met Siepie, de kat van Fiep Westendorp."),
    dict(key="puzzle", emoji="🧩", widget=W.PUZZLE, image="images/puzzelboek.jpg", book=True, h=580,
         instruction="Los de puzzel op: klik de letters in de goede volgorde.",
         title="Het wonderlijke Efteling Puzzelboek", text="Vol sprookjesachtige beeldpuzzels en quizzen."),
    dict(key="made", emoji="🌳", widget=W.PLATE, image="images/knutselwerk.jpg", last=True, h=580, pic=340, w=540,
         instruction="Dit cadeau is zelfgemaakt.",
         title="Kan je jezelf spotten?", text="Kijk goed naar de slee."),
]


def render():
    person_page("fennemijn", "Een gedicht van de Sint 🎅", POEM, GIFTS)
