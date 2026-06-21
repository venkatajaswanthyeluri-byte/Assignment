"""misconception_engine.py - Part C prototype: skills/misconceptions DataLoader + rule-based diagnosis."""

import re
from dataclasses import dataclass


@dataclass
class Skill:
    skill_id: int
    name: str
    parent_id: int | None
    curriculum: str


@dataclass
class Misconception:
    misc_id: str
    description: str
    related_skill_id: int


class DataLoader:
    def __init__(self):
        self.skills = {}
        self.misconceptions = {}

    def load_sample_data(self):
        skills = [
            (1, "Arithmetic", None, "Grade 3 Math"),
            (2, "Subtraction", 1, "Grade 3 Math"),
            (3, "2-digit Subtraction", 2, "Grade 3 Math"),
            (4, "Addition", 1, "Grade 3 Math"),
        ]
        self.skills = {s[0]: Skill(*s) for s in skills}

        miscs = [
            ("M101", "Subtracts smaller digit from larger digit per column, ignoring borrowing", 3),
            ("M102", "Adds instead of subtracting", 3),
            ("M103", "Shifts result by a factor of ten (place-value error)", 3),
        ]
        self.misconceptions = {m[0]: Misconception(*m) for m in miscs}
        return self

    def get_misconceptions_for_skill(self, skill_id):
        return [m for m in self.misconceptions.values() if m.related_skill_id == skill_id]


def parse_question(question):
    a, op, b = re.search(r"(\d+)\s*([+\-*/])\s*(\d+)", question).groups()
    return int(a), op, int(b)


def compute(a, op, b):
    return {"+": a + b, "-": a - b, "*": a * b, "/": a / b if b else None}.get(op)


def digitwise_no_borrow(a, op, b):
    if op != "-":
        return None
    width = max(len(str(a)), len(str(b)))
    da, db = str(a).zfill(width), str(b).zfill(width)
    digits = [str(abs(int(x) - int(y))) for x, y in zip(reversed(da), reversed(db))]
    return int("".join(reversed(digits)))


def operator_confusion(a, op, b):
    flip = {"+": "-", "-": "+", "*": "/", "/": "*"}.get(op)
    return compute(a, flip, b) if flip else None


def place_value_shift(a, op, b):
    correct = compute(a, op, b)
    return correct * 10 if correct is not None else None


RULES = [
    ("M101", digitwise_no_borrow, 0.9),
    ("M102", operator_confusion, 0.7),
    ("M103", place_value_shift, 0.5),
]


def infer_misconception(question: str, correct_answer: str, student_answer: str) -> list[dict]:
    """Returns a ranked list of candidate misconceptions with scores."""
    a, op, b = parse_question(question)
    correct_answer, student_answer = int(correct_answer), int(student_answer)

    if student_answer == correct_answer:
        return []

    candidates = [
        {"misc_id": misc_id, "score": score}
        for misc_id, simulate, score in RULES
        if simulate(a, op, b) == student_answer
    ]
    candidates.sort(key=lambda c: c["score"], reverse=True)
    return candidates or [{"misc_id": "UNKNOWN", "score": 0.1}]


if __name__ == "__main__":
    loader = DataLoader().load_sample_data()
    print(loader.skills)
    print(loader.misconceptions)
    print(infer_misconception("43 - 27", "16", "24"))
