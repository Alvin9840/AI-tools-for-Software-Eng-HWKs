# tests/eval/ab_eval_simple.py
from __future__ import annotations
from typing import Dict, List, TypedDict, Optional
import json

class Case(TypedDict):
    input: str
    meta: Dict[str, str]     # must contain keys "A" and "B"
    gold: Optional[str]      # optional; unused in simple mode

def load_cases(path: str) -> List[Case]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # minimal validation
    for i, item in enumerate(data):
        if "meta" not in item or not isinstance(item["meta"], dict):
            raise ValueError(f"Case {i} missing 'meta' dict")
        if "A" not in item["meta"] or "B" not in item["meta"]:
            raise ValueError(f"Case {i} meta must contain 'A' and 'B'")
        if "input" not in item:
            raise ValueError(f"Case {i} missing 'input'")
    return data

def run_simple_eval(cases: List[Case], judge_fn) -> List[Dict]:
    """
    Calls student-provided judge_fn(a, b) -> {"text": "..."}.
    Interprets first line YES/NO; anything else -> 'unsure'.
    Returns rows with: input, A, B, decision, why.
    """
    results = []
    for c in cases:
        a, b = c["meta"]["A"], c["meta"]["B"]
        out = judge_fn(a, b)
        text = (out or {}).get("text", "").strip()
        first = text.splitlines()[0].strip().upper() if text else ""
        if first.startswith("YES"):
            decision = "match"
        elif first.startswith("NO"):
            decision = "no-match"
        else:
            decision = "unsure"
        reason = "\n".join(text.splitlines()[1:]).strip() if text else ""
        results.append({
            "input": c["input"],
            "A": a,
            "B": b,
            "decision": decision,
            "why": reason[:400],
        })
    return results
