import widgets as W
from common import person_page

POEM = """Hier komt het gedicht voor Bart.
(Het gedicht komt later.)"""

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
    person_page("bart", "Hoi Bart! 🎅", POEM, GIFTS)
