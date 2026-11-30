"""Reusable weak-pattern data."""
KEYBOARD_ROWS = (
    "1234567890",
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
)
SEQUENTIAL = ("0123456789", "abcdefghijklmnopqrstuvwxyz",
              "абвгдежзийклмнопрстуфхцчшщъыьэюя")
COMMON_SUFFIXES = ("123", "1234", "!", "2024", "2025", "2026")
SERVICE_WORDS = ("google", "facebook", "instagram", "microsoft",
                 "apple", "amazon", "roblox", "discord", "steam")
LEET_TABLE = str.maketrans({"@": "a", "4": "a", "3": "e", "1": "i",
                            "!": "i", "0": "o", "$": "s", "5": "s",
                            "7": "t"})
