import streamlit as st

import ui.components.sidebar
from args_parser import parse_args

parse_args()

st.set_page_config(
    page_title="Ducky",
    page_icon="🐥",
    layout="wide"
)


ui.components.sidebar.show()

st.toast("Welcome to Ducky!", icon="🐥")

st.markdown("Welcome to Ducky, your AI-powered software developer assistant!")
st.write("Ducky is designed to help you deliver software faster and better.")
