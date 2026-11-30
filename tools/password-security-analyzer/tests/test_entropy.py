import math
from core.entropy import theoretical_entropy, shannon_entropy

def test_empty_entropy():
    assert theoretical_entropy("") == 0

def test_theoretical_entropy_formula():
    assert math.isclose(theoretical_entropy("aaaa"), 4 * math.log2(26))

def test_shannon_repetition():
    assert shannon_entropy("aaaa") == 0
    assert shannon_entropy("abab") == 1
