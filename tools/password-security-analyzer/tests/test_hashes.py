from core.hash_engine import digest_text, compare_texts, SUPPORTED

def test_all_algorithms():
    for algorithm in SUPPORTED:
        assert digest_text("hello", algorithm)

def test_hash_changes():
    assert digest_text("hello") != digest_text("Hello")

def test_compare():
    assert compare_texts("same", "same")["equal"] is True
