import glob
import os

import streamlit as st

from common import BASE, go, strooi

VIDEO = os.path.join(BASE, "sint.mp4")  # filmpje van Sinterklaas, naast app.py

# post_nl_1..4 in de map "postnl" (de extensie maakt niet uit)
POSTNL = [
    (1, "6 november: verzendlabel besteld"),
    (2, "26 november: je zending is de grens over…"),
    (3, "Case gesloten, maar het pakket stond al sinds 10 november stil"),
    (4, "Het hoofdkantoor van PostNL: gesloten"),
]

BON = ('<div class="bon{extra}"><div class="l">🎁</div><div class="m"><b>CADEAUBON</b><span>van Sinterklaas</span>'
       '<small>Geldig voor: 1 cadeau</small></div></div>')
NEE = '<div class="nee">NEE, TUURLIJK NIET!</div>'


def _set(step):
    st.session_state.intro_step = step


def render():
    ss = st.session_state
    ss.setdefault("intro_step", "claim")
    step = ss.intro_step

    if step == "claim":
        st.markdown('<div class="title">Fennemijn en Bart</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Jullie zijn niet braaf geweest en wonen te ver weg. '
                    'Daarom heeft de Sint geen zin. Hier hebben jullie maar een cadeaubon.</div>', unsafe_allow_html=True)
        st.markdown(BON.format(extra=""), unsafe_allow_html=True)
        st.write("")
        st.button("Claim", key="claim_btn", use_container_width=True, on_click=_set, args=("nee",))

    elif step == "nee":
        st.markdown('<div class="title">Fennemijn en Bart</div>', unsafe_allow_html=True)
        st.markdown(BON.format(extra=" shake"), unsafe_allow_html=True)
        st.markdown(NEE, unsafe_allow_html=True)
        import time
        time.sleep(3.2)
        ss.intro_step = "video"
        st.rerun()

    elif step == "video":
        st.markdown('<div class="title">🎅 Een boodschap van Sinterklaas</div>', unsafe_allow_html=True)
        if os.path.exists(VIDEO):
            st.video(VIDEO)
        else:
            st.warning("Zet je filmpje als 'sint.mp4' in dezelfde map als app.py.")
        st.button("Verder", key="to_postnl", on_click=_set, args=("postnl",))

    elif step == "postnl":
        st.markdown('<div class="title">We hebben echt ons best gedaan 📦</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Helaas PostNL wat minder.</div>', unsafe_allow_html=True)
        cols = st.columns(2)
        for i, (n, cap) in enumerate(POSTNL):
            files = glob.glob(os.path.join(BASE, "postnl", f"post_nl_{n}.*"))
            with cols[i % 2]:
                if files:
                    st.image(files[0], caption=cap)
                else:
                    st.warning(f"Zet post_nl_{n} in de map 'postnl'.")
        st.button("Verder", key="to_pick", on_click=_set, args=("pick",))

    else:
        strooi()
        st.markdown('<div class="title">Voor wie is het?</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Kies je naam.</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        c1.button("Bart", key="pick_bart", use_container_width=True, on_click=go, args=("bart",), kwargs={"bart_stage": "poem"})
        c2.button("Fennemijn", key="pick_fen", use_container_width=True, on_click=go, args=("fennemijn",), kwargs={"fennemijn_stage": "poem"})
