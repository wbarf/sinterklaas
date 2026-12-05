import os

import streamlit as st

from common import BASE, go, strooi

VIDEO = os.path.join(BASE, "sint.mp4")  # zet je filmpje hier neer


def render():
    ss = st.session_state
    ss.setdefault("intro_step", "video")
    if ss.intro_step == "video":
        st.markdown('<div class="title">🎅 Een boodschap van Sinterklaas</div>', unsafe_allow_html=True)
        if os.path.exists(VIDEO):
            st.video(VIDEO)
        else:
            st.warning("Zet je filmpje als 'sint.mp4' in dezelfde map als app.py.")
        st.button("Verder", key="to_pick", on_click=lambda: ss.update(intro_step="pick"))
    else:
        strooi()
        st.markdown('<div class="title">Voor wie is het?</div>', unsafe_allow_html=True)
        st.markdown('<div class="sub">Kies je naam.</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        c1.button("Bart", key="pick_bart", use_container_width=True, on_click=go, args=("bart",), kwargs={"bart_stage": "poem"})
        c2.button("Fennemijn", key="pick_fen", use_container_width=True, on_click=go, args=("fennemijn",), kwargs={"fennemijn_stage": "poem"})
