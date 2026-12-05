import widgets as W
from common import person_page

POEM = """Lieve Bart,

Dit jaar had de Sint een flinke reis voor de boeg,
Helemaal naar de andere kant van de wereld: dat is ver genoeg!
Eerst woonde je in Amerika, met plezier en met veel zin,
Maar sinds de zomer woon je in Sydney, met Fennemijn: een nieuw begin.

Bij Accenture help je als Managing Director bedrijven vooruit,
Met AI en transformatie haal je het beste eruit.

Je Jeep in Amerika had meer upgrades dan je kon tellen,
En over het kamperen kun je mooie verhalen vertellen.

Ook in Australië wacht er een avontuur,
In de stad, aan de kust, en in de natuur.
Of je nu op pad gaat of 's nachts het huis uit moet,
Door een vals brandalarm, dan zijn twee zaklampen goed.

Volgende week verhuis je, in dezelfde flat, naar een groter balkon,
Zodat Toby straks ook kan genieten van de zon.
Want Toby komt eraan, met zijn kwispelende staart,
Voor hem is een groter balkon zeker wat waard.

In Amerika was je gazon altijd perfect en fijn,
Op je balkon mag het straks ook een beetje groen zijn.

Over vibe coding praat je graag, dat is geen geheim,
Dus Sint kocht een boek erover, dat past precies in dit rijm.

De kentekens in Australië zijn niet zo mooi als thuis,
Dus Sint knutselde er zelf een, voor in je nieuwe huis.

Voor nu: geniet van de zon en van alles wat je ziet,
Veel plezier met je cadeaus, en de groeten van Piet!

Liefs, Sint en Piet"""

GIFTS = [
    dict(key="flash", emoji="🔦", widget=W.FLASH, image="images/zaklampen.jpg", badge="2×",
         instruction="Vind je cadeau door met je muis (of vinger) over het donkere scherm te bewegen.",
         title="2 mini-zaklampen", text="Twee zaklampjes, want je weet nooit wanneer het donker wordt. Ze stonden op je verlanglijstje."),
    dict(key="grass", emoji="🌱", widget=W.GRASS, image="images/gras.jpg", badge="6×",
         instruction="Strijk met je muis (of vinger) over de grond om het gras te laten groeien.",
         title="Een stukje tuin", text="Voor als je je gazon mist. Zes stukjes gras om je eigen mini-tuin mee te bouwen, voor op je nieuwe balkon. Daar kan Toby ook van genieten 🐕"),
    dict(key="book", emoji="📘", widget=W.AGENTS, image="images/boek.jpg", book=True, h=580,
         instruction="Even geduld: AI-agents zoeken een cadeautje voor je.",
         title="Vibe Code Income Machine", text="Veel leesplezier, Bart!"),
    dict(key="plate", emoji="🚙", widget=W.PLATE, image="images/kenteken.jpg", last=True, h=580, pic=340, w=540,
         instruction="Dit cadeau is zelfgemaakt.",
         title="Je eigen kenteken: BDG", text="Helemaal zelf gemaakt, als vervanging voor de saaie Australische nummerborden, gebaseerd op de leuke Amerikaanse."),
]


def render():
    person_page("bart", "Een gedicht van de Sint 🎅", POEM, GIFTS)
