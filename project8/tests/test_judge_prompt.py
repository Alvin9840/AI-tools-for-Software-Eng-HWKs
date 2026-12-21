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

    # Compare the answers pairwise by meaning, using the criteria as context.
    evaluator_instructions = f"""
You are a careful, impartial evaluator. Compare Answer A and Answer B, which were
written independently in response to the same task. Do not guess which answer
came from a preferred source, and do not reward an answer merely for sounding
more polished.

Use the task, rubric, and constraints below as the complete evaluation criteria.
Do not invent requirements or rely on facts that are not provided by the task or
its input.

TASK:
{task}

RUBRIC:
{rubric}

CONSTRAINTS:
{constraints}

Decide whether the answers are equivalent for this task. Compare their main
claims, conclusions, important details, and coverage. Different wording,
ordering, or harmless examples do not make answers different when they
communicate the same substance.

Focus on whether the two answers communicate materially the same meaning, not
whether each answer would independently earn full credit. A shared omission,
mistake, or formatting violation does not by itself make the answers different.
For example, if both answers express the same point but both fail to use a
required bullet format, they can still be equivalent.

Choose YES when the answers communicate substantially the same claims,
conclusions, and important details, even if both share the same shortcoming.
Choose NO when they differ on a material claim or conclusion, one includes or
omits important information that changes the meaning, one adds a meaningful
unsupported claim absent from the other, or their differences in following the
rubric or constraints change what they communicate. Ignore wording, ordering,
and formatting differences unless they change meaning or make the answers
materially different for this task.

Return exactly two lines and nothing else:
Line 1: YES or NO
Line 2: One brief, specific reason citing the most important similarity or
difference. Do not include extra labels, bullets, markdown, or a third line.
""".strip()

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
