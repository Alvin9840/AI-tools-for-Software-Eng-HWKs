import asyncio
import streamlit as st

from services import prompts
from ui.components import sidebar
from ui.interactions import chat_handler, book_handler

st.set_page_config(
    page_title="Quick Chat",
    page_icon="💬",
    layout="wide"
)

sidebar.show()

st.header("Quick Chat")
chat_mode = st.radio(
    "Chat mode",
    [
        "Coding assistant",
        "Requirements analyst (V1)",
        "Product discovery facilitator (V2)",
    ],
    horizontal=True,
)

if chat_mode == "Requirements analyst (V1)":
    st.write("V1: Clarify feature requests and define testable requirements.")
    system_prompt = prompts.requirements_analyst_system_prompt()
    chat_placeholder = "Describe a feature idea or requirement..."
    ask_book = False
elif chat_mode == "Product discovery facilitator (V2)":
    st.write("V2: Explore the user problem, desired outcome, scope, and acceptance criteria.")
    system_prompt = prompts.product_discovery_facilitator_v2_system_prompt()
    chat_placeholder = "Describe a product idea or user problem..."
    ask_book = False
else:
    st.write("Get instant answers to your software development and coding questions.")
    system_prompt = prompts.quick_chat_system_prompt()
    chat_placeholder = "Ask a software development or coding question..."
    ask_book = st.checkbox("Ask the Pragmatic Programmer book?", value=False)

# Start a fresh conversation when the mode changes so its system prompt and history
# always match the selected assistant.
if st.session_state.get("chat_mode") != chat_mode:
    st.session_state.chat_mode = chat_mode
    st.session_state.messages = [{"role": "system", "content": system_prompt}]

# Print all messages in the session state
for message in [m for m in st.session_state.messages if m["role"] != "system"]:
    avatar = "🔎" if message["role"] == "evidence" else None
    if avatar:
        with st.chat_message(message["role"], avatar=avatar):
            page_number = message["page_number"]
            with st.expander(f"See page {page_number}", expanded=False):
                st.markdown(message["content"], unsafe_allow_html=True)

    else:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


# React to the user prompt
if prompt := st.chat_input(chat_placeholder):
    if ask_book:
        asyncio.run(book_handler.ask_book(st.session_state.messages, prompt))
        st.rerun()
    else:
        asyncio.run(chat_handler.chat(st.session_state.messages, prompt))
        st.rerun()
