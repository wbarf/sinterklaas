import streamlit as st

import widgets as W
from common import go, hub

POEM = """Hier komt het gedicht voor Bart.
(Dat schrijven we straks samen.)"""

GIFTS = [
    dict(key="flash", emoji="🔦", widget=W.FLASH, image="images/zaklampen.jpg", badge="2×",
         instruction="Vind je cadeau door met je muis (of vinger) over het donkere scherm te bewegen.",
         title="2 mini-zaklampen", text="Twee zaklampjes, want je weet nooit wanneer het donker wordt. Ze stonden op je verlanglijstje."),
    dict(key="grass", emoji="🌱", widget=W.GRASS, image="images/gras.jpg", badge="6×",
         instruction="Strijk met je muis (of vinger) over de grond om het gras te laten groeien.",
         title="Een stukje tuin", text="Voor als je je gazon mist. Zes stukjes gras om je eigen mini-tuin mee te bouwen, voor op je nieuwe balkon. Daar kan Toby ook van genieten 🐕"),
    dict(key="book", emoji="📘", widget=W.AGENTS, image="images/boek.jpg", h=540,
         instruction="Even geduld: onze AI-agents zoeken een cadeautje voor je.",
         title="Vibe Code Income Machine", text="Veel leesplezier, Bart!"),
    dict(key="plate", emoji="🚙", widget=W.PLATE, image="images/kenteken.jpg", last=True, h=560, pic=320, w=520,
         instruction="Dit cadeau hebben we zelf gemaakt.",
         title="Je eigen kenteken: BDG", text="Helemaal zelf gemaakt, als vervanging voor de saaie Australische nummerborden, gebaseerd op de leuke Amerikaanse."),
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

    else:
        st.markdown('<div class="title">Open je cadeaus</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Klik een paar keer op een pakje om het open te maken.</div>', unsafe_allow_html=True)
        all_open = hub(GIFTS, "bart")
        st.write("")
        if all_open:
            st.button("🎉 Alles open! Klik hier om verder te gaan", key="to_end", use_container_width=True,
                      on_click=go, args=("intro",), kwargs={"intro_step": "pick"})
        st.button("← Terug", key="gifts_back", on_click=lambda: ss.update(bart_stage="poem"))

