"""Cryptographically secure password and passphrase generation."""
import secrets
import string

AMBIGUOUS = set("O0Il1|`'\"")

def generate_password(length=20, lowercase=True, uppercase=True, digits=True,
                      symbols=True, exclude_ambiguous=False, count=1):
    if not 16 <= length <= 128:
        raise ValueError("Length must be between 16 and 128.")
    if not 1 <= count <= 20:
        raise ValueError("Count must be between 1 and 20.")
    groups = []
    if lowercase: groups.append(string.ascii_lowercase)
    if uppercase: groups.append(string.ascii_uppercase)
    if digits: groups.append(string.digits)
    if symbols: groups.append("!@#$%^&*()-_=+[]{}:,.?")
    if not groups:
        raise ValueError("Select at least one character group.")
    if exclude_ambiguous:
        groups = ["".join(c for c in group if c not in AMBIGUOUS) for group in groups]
    if any(not group for group in groups):
        raise ValueError("A selected character group became empty.")
    alphabet = "".join(groups)
    output = []
    for _ in range(count):
        chars = [secrets.choice(group) for group in groups]
        chars.extend(secrets.choice(alphabet) for _ in range(length - len(chars)))
        secrets.SystemRandom().shuffle(chars)
        output.append("".join(chars))
    return output

def generate_passphrase(word_count=6, separator="-"):
    if not 4 <= word_count <= 12:
        raise ValueError("Word count must be between 4 and 12.")
    if len(separator) > 4:
        raise ValueError("Separator must be at most four characters.")
    # A built-in curated list keeps generation fully offline.
    words = ("amber", "anchor", "apricot", "badger", "bamboo", "beacon",
             "birch", "breeze", "cactus", "candle", "cedar", "comet",
             "coral", "cricket", "dawn", "delta", "dolphin", "ember",
             "falcon", "fern", "fjord", "forest", "galaxy", "glacier",
             "harbor", "hazel", "heron", "island", "jasmine", "lantern",
             "maple", "meadow", "meteor", "nectar", "ocean", "olive",
             "otter", "pebble", "pepper", "planet", "pocket", "quartz",
             "raven", "river", "rocket", "saffron", "shadow", "silver",
             "spruce", "summit", "thunder", "tulip", "velvet", "willow")
    return separator.join(secrets.choice(words).strip() for _ in range(word_count))
