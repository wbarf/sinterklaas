import streamlit as st

from common import go

# TODO: zelfde opzet als bart.py (gedicht + cadeaus via common.hub)


def render():
    st.markdown('<div class="title">Hoi Fennemijn! 🎅</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">Jouw cadeaus komen eraan…</div>', unsafe_allow_html=True)
    st.button("← Terug", key="fen_back", on_click=go, args=("intro",), kwargs={"intro_step": "pick"})
