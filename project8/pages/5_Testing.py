# pages/testing.py
import os
import subprocess
import json
import streamlit as st

st.set_page_config(page_title="Ducky • Testing", layout="wide")
st.title("Ducky • Testing")

tab1, tab2 = st.tabs(["API Tests (RESPX)", "Prompt A/B (Judge)"])

# ------------------------------ Tab 1: API Tests -------------------------------
with tab1:
    st.write("Runs **all** tests in the `tests/` folder. Network calls must be mocked.")
    if st.button("Run pytest"):
        proc = subprocess.run(["pytest", "-vv", "-s"], capture_output=True, text=True)
        st.subheader("pytest output")
        st.code(proc.stdout or "(no output)")
        if proc.returncode != 0:
            st.error("Test failures detected")
            if proc.stderr:
                st.subheader("stderr")
                st.code(proc.stderr)
        else:
            st.success("All tests passed")

# --------------------------- Tab 2: Prompt A/B (Judge) -------------------------
with tab2:
    st.write("Loads two sample datasets and uses the student **judge prompt** to decide match / no-match / unsure.")
    match_path = "tests/data/judge_matching.json"
    nomatch_path = "tests/data/judge_nonmatching.json"

    # Judge parameters may be provided via env (students can use them inside their judge prompt)
    task = os.getenv("PROMPT_TASK", "Summarize the text in 3 bullet points.")
    rubric = os.getenv("PROMPT_RUBRIC", "Concise, factual, covers key points.")
    constraints = os.getenv("PROMPT_CONSTRAINTS", "Exactly 3 bullet points; no extra text.")

    # Import simple eval runner
    try:
        from tests.eval.ab_eval_simple import load_cases, run_simple_eval
    except Exception as e:
        st.error(f"Could not import eval runner: {e}")
        st.stop()

    # Import the student judge factory
    judge_fn = None
    try:
        from tests.test_judge_prompt import judge_fn_factory
        judge_fn = judge_fn_factory(task, rubric, constraints)
    except Exception as e:
        st.warning(f"Could not import student judge_fn_factory from tests/test_judge_prompt.py: {e}")

    st.subheader("Matching cases")
    if os.path.exists(match_path):
        if judge_fn is None:
            st.info("Waiting for student judge_fn_factory...")
        else:
            try:
                cases = load_cases(match_path)
                results = run_simple_eval(cases, judge_fn)
                st.write(f"Total: {len(results)}")
                st.dataframe(results, width='stretch')
            except Exception as e:
                st.error(f"Error running matching eval: {e}")
    else:
        st.info(f"Missing dataset: `{match_path}`")

    st.subheader("Non-matching cases")
    if os.path.exists(nomatch_path):
        if judge_fn is None:
            st.info("Waiting for student judge_fn_factory...")
        else:
            try:
                cases = load_cases(nomatch_path)
                results = run_simple_eval(cases, judge_fn)
                st.write(f"Total: {len(results)}")
                st.dataframe(results, width='stretch')
            except Exception as e:
                st.error(f"Error running non-matching eval: {e}")
    else:
        st.info(f"Missing dataset: `{nomatch_path}`")

    st.caption("Tip: If the judge output's first line isn't YES or NO, the result shows as **unsure** to highlight uncertainty.")
