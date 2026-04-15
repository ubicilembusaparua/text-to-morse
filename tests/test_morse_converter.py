"""Tests for text-to-Morse conversion behavior."""

import unittest

from morse_converter import morse_to_text, text_to_morse


class TextToMorseTests(unittest.TestCase):
    def test_basic_letters(self) -> None:
        result, unsupported = text_to_morse("SOS")
        self.assertEqual(result, "... --- ...")
        self.assertEqual(unsupported, [])

    def test_case_insensitive(self) -> None:
        result, unsupported = text_to_morse("sOs")
        self.assertEqual(result, "... --- ...")
        self.assertEqual(unsupported, [])

    def test_word_separator(self) -> None:
        result, unsupported = text_to_morse("HELLO WORLD")
        self.assertEqual(result, ".... . .-.. .-.. --- / .-- --- .-. .-.. -..")
        self.assertEqual(unsupported, [])

    def test_digits_and_punctuation(self) -> None:
        result, unsupported = text_to_morse("2026!")
        self.assertEqual(result, "..--- ----- ..--- -.... -.-.--")
        self.assertEqual(unsupported, [])

    def test_unsupported_characters_reported_once(self) -> None:
        result, unsupported = text_to_morse("Hi 🙂🙂 #")
        self.assertEqual(result, ".... ..")
        self.assertEqual(unsupported, ["🙂", "#"])

    def test_blank_input(self) -> None:
        result, unsupported = text_to_morse("   \n\t")
        self.assertEqual(result, "")
        self.assertEqual(unsupported, [])

    def test_morse_to_text_basic(self) -> None:
        result, unsupported = morse_to_text(".... . .-.. .-.. --- / .-- --- .-. .-.. -..")
        self.assertEqual(result, "HELLO WORLD")
        self.assertEqual(unsupported, [])

    def test_morse_to_text_reports_bad_tokens(self) -> None:
        result, unsupported = morse_to_text(".... . x / .-- ---")
        self.assertEqual(result, "HE WO")
        self.assertEqual(unsupported, ["x"])


if __name__ == "__main__":
    unittest.main()
