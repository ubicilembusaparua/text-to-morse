"""Core text-to- and Morse-to-text conversion utilities."""

from __future__ import annotations

from typing import List, Tuple

MORSE_CODE_MAP = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "!": "-.-.--",
    "'": ".----.",
    '"': ".-..-.",
    "/": "-..-.",
    "(": "-.--.",
    ")": "-.--.-",
    "&": ".-...",
    ":": "---...",
    ";": "-.-.-.",
    "=": "-...-",
    "+": ".-.-.",
    "-": "-....-",
    "_": "..--.-",
    "$": "...-..-",
    "@": ".--.-.",
}


SUPPORTED_CHARACTERS = "".join(sorted(MORSE_CODE_MAP.keys()))
MORSE_TO_TEXT_MAP = {value: key for key, value in MORSE_CODE_MAP.items()}


def text_to_morse(text: str) -> Tuple[str, List[str]]:
    """Convert plain text into Morse code.

    Returns a tuple of:
    1) Morse code output using one space between letters and " / " between words
    2) Unsupported characters encountered in first-seen order
    """
    if not text:
        return "", []

    unsupported: List[str] = []
    seen = set()
    morse_words: List[str] = []

    for raw_word in text.split():
        encoded_letters: List[str] = []
        for char in raw_word:
            upper_char = char.upper()
            if upper_char in MORSE_CODE_MAP:
                encoded_letters.append(MORSE_CODE_MAP[upper_char])
            elif char not in seen:
                seen.add(char)
                unsupported.append(char)

        if encoded_letters:
            morse_words.append(" ".join(encoded_letters))

    return " / ".join(morse_words), unsupported


def morse_to_text(morse_code: str) -> Tuple[str, List[str]]:
    """Convert Morse code into plain text.

    Words may be separated by "/" or "|". Unsupported Morse tokens are
    returned in first-seen order.
    """
    if not morse_code:
        return "", []

    normalized_code = morse_code.replace("|", "/")
    words: List[str] = []
    unsupported: List[str] = []
    seen = set()

    for raw_word in normalized_code.split("/"):
        decoded_letters: List[str] = []
        for token in raw_word.strip().split():
            if token in MORSE_TO_TEXT_MAP:
                decoded_letters.append(MORSE_TO_TEXT_MAP[token])
            elif token not in seen:
                seen.add(token)
                unsupported.append(token)

        if decoded_letters:
            words.append("".join(decoded_letters))

    return " ".join(words), unsupported
