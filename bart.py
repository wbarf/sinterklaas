import streamlit as st

import widgets as W
from common import go, hub, strooi

POEM = """Hier komt het gedicht voor Bart.
(Dat schrijven we straks samen.)"""

SIGN_OFF = "Fijne Sinterklaas, Bart! 🎅"

GIFTS = [
    dict(key="flash", emoji="🔦", widget=W.FLASH, image="images/zaklampen.jpg", badge="2×",
         instruction="Vind je cadeau door met je muis (of vinger) over het donkere scherm te bewegen.",
         title="2 mini-zaklampen", text="Twee zaklampjes, want je weet nooit wanneer het donker wordt. Ze stonden op je verlanglijstje."),
    dict(key="grass", emoji="🌱", widget=W.GRASS, image="images/gras.jpg", badge="6×",
         instruction="Strijk met je muis (of vinger) over de grond om het gras te laten groeien.",
         title="Kunstgras voor een mini-tuin", text="Zes stukjes gras (15 × 15 cm) in drie hoogtes, voor als je je tuin in Amerika mist."),
    dict(key="book", emoji="📘", widget=W.AGENTS, image="images/boek.jpg", h=500,
         instruction="Even geduld: onze AI-agents zoeken een cadeautje voor je.",
         title="Vibe Code Income Machine", text="Het boek van John Zucker over vibe coding. Handig voor je AI-implementatie bij Accenture."),
    dict(key="plate", emoji="🚙", widget=W.PLATE, image="images/kenteken.jpg", last=True,
         instruction="Dit cadeau is zelfgemaakt. Kijk goed…",
         title="Je eigen kenteken: BDG", text="Zelf gemaakt, als vervanging voor de mooie Amerikaanse nummerborden."),
]


def render():
    ss = st.session_state
    ss.setdefault("bart_stage", "poem")
    stage = ss.bart_stage

    if stage == "poem":
        st.markdown('<div class="title">Hoi Bart! 🎅</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="poem">{POEM.replace(chr(10), "<br>")}</div>', unsafe_allow_html=True)
        st.write("")
        st.button("Naar de cadeaus", key="to_gifts", on_click=lambda: ss.update(bart_stage="gifts"))

    elif stage == "gifts":
        st.markdown('<div class="title">Open je cadeaus</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Klik een paar keer op een pakje om het open te maken.</div>', unsafe_allow_html=True)
        all_open = hub(GIFTS, "bart")
        st.write("")
        if all_open:
            st.button("Alles open!", key="to_end", on_click=lambda: ss.update(bart_stage="end"))
        st.button("← Terug", key="gifts_back", on_click=lambda: ss.update(bart_stage="poem"))

    else:
        strooi()
        st.balloons()
        st.markdown(f'<div class="title">{SIGN_OFF}</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Liefs van ons.</div>', unsafe_allow_html=True)
        st.button("← Terug naar het begin", key="end_back", on_click=go, args=("intro",), kwargs={"intro_step": "pick"})
        st.button("Cadeaus nog eens bekijken", key="end_again", on_click=lambda: ss.update(bart_stage="gifts"))
