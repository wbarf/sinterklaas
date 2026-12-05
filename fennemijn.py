import widgets as W
from common import person_page

POEM = """Hier komt het gedicht voor Fennemijn.
(Het gedicht komt later.)"""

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
    person_page("fennemijn", "Hoi Fennemijn! 🎅", POEM, GIFTS)
