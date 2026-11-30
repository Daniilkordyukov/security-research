"""Input validation helpers."""
def validate_text(value, field="value", max_length=4096):
    if not isinstance(value, str):
        raise TypeError(f"{field} must be text.")
    if len(value) > max_length:
        raise ValueError(f"{field} exceeds the {max_length}-character limit.")
    return value
