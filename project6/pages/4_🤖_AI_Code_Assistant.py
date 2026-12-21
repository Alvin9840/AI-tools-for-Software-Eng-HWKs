"""
AI Code Assistant - Advanced AI‑powered code development with Monaco editor integration
"""

"""Implementation notes
-------------------------
This page provides four core capabilities:

1. **Code Review** – Users can paste code and receive a thorough review.
2. **Debugging** – Users supply code and an error message; the model returns a fixed version.
3. **Code Modification** – Users describe a change in natural language and get modified code.
4. **Reset** – Clears all session state so the user can start over.

All three LLM‑driven actions share the same workflow:

* Build a prompt using the functions from ``services.prompts``.
* Create a conversation starter with ``services.llm.create_conversation_starter``.
* Stream the LLM response via ``ui.interactions.chat_handler.run_conversation``.
* Extract the JSON payload with ``services.extract.extract_json_response``.
* Render the explanation (markdown → HTML) using ``services.extract.format_code_explanation``.

The Monaco editor (``streamlit_monaco``) is used for code editing. Session state keys are
``code`` (current editor content), ``review_output``, ``debug_output`` and ``modify_output``.
"""

import asyncio
import streamlit as st

# ``streamlit_monaco`` may not be available in all environments (e.g., during unit tests).
# Import it lazily and fall back to a simple ``st.text_area`` editor if the import fails.
try:
    from streamlit_monaco import st_monaco  # type: ignore
    _monaco_component = st_monaco.__globals__["render_component"]
except Exception:  # pragma: no cover
    st.warning("streamlit_monaco not installed – falling back to basic text area.")
    _monaco_component = None

    def st_monaco(*, value: str = "", language: str = "python", key: str = None):  # noqa: D401
        """Fallback editor returning the text area content.

        The signature mirrors ``streamlit_monaco.st_monaco`` for compatibility.
        """
        return st.text_area("Code (fallback editor)", value=value, key=key)


def _code_editor(value: str, key: str):
    if _monaco_component is None:
        return st_monaco(value=value, language="python", key=key)
    return _monaco_component(
        value=value,
        height="200px",
        language="python",
        lineNumbers=True,
        minimap=False,
        theme="streamlit",
        key=key,
    )

from services import prompts, llm, extract
from ui.interactions import chat_handler

st.set_page_config(page_title="AI Code Assistant", layout="wide")

st.title("🤖 AI Code Assistant")
st.caption("Advanced AI‑powered code development with Monaco editor integration")

# ---------------------------------------------------------------------------
# Session state initialisation
# ---------------------------------------------------------------------------
if "code" not in st.session_state:
    st.session_state.code = ""  # default empty editor
if "review_output" not in st.session_state:
    st.session_state.review_output = None
if "debug_output" not in st.session_state:
    st.session_state.debug_output = None
if "modify_output" not in st.session_state:
    st.session_state.modify_output = None

# ---------------------------------------------------------------------------
# Helper to run a prompt and display results
# ---------------------------------------------------------------------------
def _run_llm(prompt: str) -> tuple[dict | None, str]:
    """Run the LLM with *prompt* and return (json_dict, raw_response).

    The function streams the response into a placeholder, then parses the JSON
    using ``services.extract.extract_json_response``.
    """
    placeholder = st.empty()
    messages = llm.create_conversation_starter(prompt)
    # Use asyncio.run because Streamlit runs in sync context
    messages, full_response = asyncio.run(chat_handler.run_conversation(messages, placeholder))
    # Extract JSON payload
    modified_code, explanation = extract.extract_json_response(full_response)
    return {"modified_code": modified_code, "explanation": explanation}, full_response

# ---------------------------------------------------------------------------
# Layout – use tabs for each functionality
# ---------------------------------------------------------------------------
tab_review, tab_debug, tab_modify, tab_reset = st.tabs(["🔎 Review", "🐞 Debug", "✏️ Modify", "♻️ Reset"])

# ------------------------------ Review Tab ------------------------------
with tab_review:
    st.subheader("Code Review")
    # Monaco editor for code input
    code = _code_editor(value=st.session_state.code, key="editor_review")
    st.session_state.code = code

    if st.button("Run Review", key="run_review"):
        with st.spinner("Analyzing code…"):
            result, _ = _run_llm(prompts.review_prompt(code))
        if result:
            if result["modified_code"]:
                st.code(result["modified_code"], language="python")
            st.markdown(extract.format_code_explanation(result["explanation"]))
            st.session_state.review_output = result

# ------------------------------ Debug Tab ------------------------------
with tab_debug:
    st.subheader("Debug Code")
    code = _code_editor(value=st.session_state.code, key="editor_debug")
    st.session_state.code = code
    error_msg = st.text_input("Error message / description", key="debug_error")

    if st.button("Run Debug", key="run_debug"):
        if not error_msg.strip():
            st.error("Please provide an error message.")
        else:
            with st.spinner("Debugging code…"):
                prompt = prompts.debug_prompt(error_msg, code)
                result, _ = _run_llm(prompt)
            if result:
                if result["modified_code"]:
                    st.code(result["modified_code"], language="python")
                st.markdown(extract.format_code_explanation(result["explanation"]))
                st.session_state.debug_output = result

# ------------------------------ Modify Tab ------------------------------
with tab_modify:
    st.subheader("Modify Code")
    code = _code_editor(value=st.session_state.code, key="editor_modify")
    st.session_state.code = code
    user_req = st.text_input("Modification request (natural language)", key="modify_request")

    if st.button("Run Modification", key="run_modify"):
        if not user_req.strip():
            st.error("Please describe the modification you want.")
        else:
            with st.spinner("Applying modification…"):
                prompt = prompts.modify_code_prompt(user_req, code)
                result, _ = _run_llm(prompt)
            if result:
                if result["modified_code"]:
                    st.code(result["modified_code"], language="python")
                st.markdown(extract.format_code_explanation(result["explanation"]))
                st.session_state.modify_output = result

# ------------------------------ Reset Tab ------------------------------
with tab_reset:
    st.subheader("Reset Session")
    st.write("Clear all code, history and generated outputs to start fresh.")
    if st.button("Reset Everything", key="reset_button"):
        for key in ["code", "review_output", "debug_output", "modify_output"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
