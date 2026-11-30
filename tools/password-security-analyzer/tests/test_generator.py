import string
import pytest
from core.password_generator import generate_password, generate_passphrase

def test_generator_constraints():
    values = generate_password(24, True, True, True, True, True, 4)
    assert len(values) == 4
    for value in values:
        assert len(value) == 24
        assert any(c in string.ascii_lowercase for c in value)
        assert any(c in string.ascii_uppercase for c in value)
        assert any(c in string.digits for c in value)
        assert any(c in "!@#$%^&*()-_=+[]{}:,.?" for c in value)

def test_invalid_length():
    with pytest.raises(ValueError):
        generate_password(8)

def test_passphrase():
    assert len(generate_passphrase(5).split("-")) == 5
