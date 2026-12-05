import streamlit as st

st.set_page_config(page_title="Sinterklaas 🎁", page_icon="🎅", layout="centered")

import bart, common, fennemijn, intro  # noqa: E402

common.style()
st.session_state.setdefault("page", "intro")
{"intro": intro.render, "bart": bart.render, "fennemijn": fennemijn.render}[st.session_state.page]()
