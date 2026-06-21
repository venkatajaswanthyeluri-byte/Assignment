"""Run with: python3 test_misconception_engine.py"""

from misconception_engine import infer_misconception


def test_43_minus_27():
    result = infer_misconception("43 - 27", "16", "24")
    assert result[0]["misc_id"] == "M101", result
    print("PASS: 43 - 27 = 24 -> M101")


def test_correct_answer():
    assert infer_misconception("43 - 27", "16", "16") == []
    print("PASS: correct answer -> []")


def test_operator_confusion():
    result = infer_misconception("43 - 27", "16", "70")
    assert result[0]["misc_id"] == "M102", result
    print("PASS: 43 - 27 = 70 -> M102")


def test_unknown():
    result = infer_misconception("43 - 27", "16", "99")
    assert result[0]["misc_id"] == "UNKNOWN", result
    print("PASS: unmatched answer -> UNKNOWN")


if __name__ == "__main__":
    test_43_minus_27()
    test_correct_answer()
    test_operator_confusion()
    test_unknown()
    print("All tests passed.")
