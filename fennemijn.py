import widgets as W
from common import person_page

POEM = """Hier komt het gedicht voor Fennemijn.
(Het gedicht komt later.)"""

GIFTS = [
    dict(key="labels", emoji="🏷️", widget=W.LABELS, image="images/labels.jpg", badge="12×",
         instruction="Tik op de labels om ze los te maken.",
         title="Cadeaulabels van Nijntje", text="Twaalf labels met Nijntje en Boris, voor al je volgende cadeautjes."),
    dict(key="stickers", emoji="🐈‍⬛", widget=W.STICKERS, image="images/stickers.jpg", badge="2×",
         instruction="Tik op het vel om stickers te plakken.",
         title="Stickers van Siepie", text="Twee vellen met Siepie, de kat van Fiep Westendorp."),
    dict(key="puzzle", emoji="🧩", widget=W.PUZZLE, image="images/puzzelboek.jpg", book=True, h=660,
         instruction="Los de puzzel op: klik de letters in de goede volgorde.",
         title="Het wonderlijke Efteling Puzzelboek", text="Vol sprookjesachtige beeldpuzzels en quizzen."),
    dict(key="made", emoji="🌳", widget=W.PLATE, image="images/knutselwerk.jpg", last=True, h=680, pic=380, w=580,
         instruction="Dit cadeau is zelfgemaakt.",
         title="Zelfgemaakt", text="Helemaal zelf ingekleurd en uitgeknipt."),
]


def render():
    person_page("fennemijn", "Hoi Fennemijn! 🎅", POEM, GIFTS)
