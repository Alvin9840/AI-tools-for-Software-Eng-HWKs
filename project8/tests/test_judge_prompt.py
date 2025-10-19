import os
import re
import services.llm  # expects services/llm.py in the repo

"""
Students implement ONLY the judge prompt here.

Required API:
- Define judge_fn_factory(task: str, rubric: str, constraints: str) -> Callable[[str, str], dict]
- The returned judge_fn(a: str, b: str) MUST return {"text": "..."} where:
    line 1 is exactly YES or NO, and line 2 is a short reason.

The Streamlit page will import:
    from tests.test_judge_prompt import judge_fn_factory
and call it with env-provided task/rubric/constraints.
"""

# Optional switches for instructors / students
USE_LLM = os.getenv("JUDGE_USE_LLM", "0") in {"1", "true", "True"}

def judge_fn_factory(task: str, rubric: str, constraints: str):
    """
    Students:
      1) WRITE your evaluator instructions below (the English that tells the model how to judge).
      2) Optionally CALL the model via services.llm.converse_sync().
      3) MUST return {"text": "..."} with first line YES/NO, second line a short reason.

    Note:
      - task/rubric/constraints are injected from .env and passed in by the UI.
      - You are responsible for composing the final instructions.
    """

    # --------- STUDENT TODO: WRITE YOUR EVALUATOR INSTRUCTIONS HERE ----------
    # Replace the string below with your own clear evaluation rubric.
    # You can reference {task}, {rubric}, and {constraints}.
    evaluator_instructions = f"""
You are an evaluator comparing two answers (A and B) for the SAME task.

Task:
{task}

Rubric (what counts as correct):
{rubric}

Hard constraints (formatting / must-include):
{constraints}

Decide if A and B are equivalent for the task and rubric above.

Respond with exactly two lines:
- Line 1: YES or NO
- Line 2: One short reason for your decision
""".strip()
    # ------------------------------------------------------------------------

    def _coerce_yes_no(text: str) -> str:
        """Normalize the first line to YES/NO; fall back to NO if unclear."""
        if not text:
            return "NO\nEmpty judge output."
        lines = text.strip().splitlines()
        head = lines[0].strip().upper()
        if head.startswith("YES"):
            head = "YES"
        elif head.startswith("NO"):
            head = "NO"
        else:
            head = "NO"
            lines = [head, "First line was not YES/NO."]
        # Ensure we always have a short reason on line 2
        reason = lines[1].strip() if len(lines) > 1 else "No reason provided."
        return f"{head}\n{reason}"

    def judge_fn(a: str, b: str) -> dict:
        """
        Return shape: {"text": "YES|NO\\n<short reason>"}
        """
        if not USE_LLM:
            # Deterministic baseline so UI works even without keys/network:
            norm = lambda s: re.sub(r"\s+", " ", s.strip().lower())
            if norm(a) == norm(b):
                return {"text": "YES\nIdentical after normalization (stub mode)."}
            return {"text": "NO\nDiffer in content after normalization (stub mode)."}

        # Build a single prompt string for services.llm
        prompt = (
            evaluator_instructions
            + "\n\nAnswer A:\n"
            + a
            + "\n\nAnswer B:\n"
            + b
            + "\n"
        )

        try:
            # Expected API: text, messages = services.llm.converse_sync(prompt, messages)
            # If your services.llm has a different signature, adjust here.
            text, _ = services.llm.converse_sync(prompt, [])
            return {"text": _coerce_yes_no(text)}
        except Exception as e:
            # Always return a valid YES/NO first line, even on error.
            return {"text": f"NO\nError calling LLM: {e}"}

    return judge_fn
