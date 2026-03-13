import streamlit as st
import pathlib

st.set_page_config(
    page_title="Cell Evolution Simulator",
    page_icon="🧬",
    layout="wide",
)

html = pathlib.Path(__file__).parent / "cell-evolution.html"
st.components.v1.html(html.read_text(encoding="utf-8"), height=800, scrolling=False)
