"""Small standard-library tests for the cipher functions."""

import unittest

from cipher_tool import brute_force, caesar
from vigenere_tool import break_vigenere_by_frequency, vigenere


class CaesarTests(unittest.TestCase):
    def test_encrypt_decrypt_preserves_case_and_punctuation(self):
        encrypted = caesar("Hello, Z9!", 3)
        self.assertEqual(encrypted, "Khoor, C9!")
        self.assertEqual(caesar(encrypted, -3), "Hello, Z9!")

    def test_large_shift_wraps_and_brute_force_has_26_candidates(self):
        self.assertEqual(caesar("Az z!", 30), "Ed d!")
        candidates = brute_force("KHOOR")
        self.assertEqual(len(candidates), 26)
        self.assertIn((23, "HELLO"), candidates)


class VigenereTests(unittest.TestCase):
    def test_round_trip_preserves_case_and_nonletters(self):
        text = "Attack at Dawn! 42"
        encrypted = vigenere(text, "LEMON")
        self.assertEqual(encrypted, "Lxfopv ef Rnhr! 42")
        self.assertEqual(vigenere(encrypted, "lemon", decrypt=True), text)

    def test_invalid_keys_are_rejected(self):
        for key in ("", "AB1", "A B", "É", "ß"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    vigenere("Hello", key)

    def test_frequency_attack_recovers_key_from_long_english_sample(self):
        paragraph = (
            "The history of science shows that careful observation and clear reasoning "
            "help people explain the world. Students compare evidence, ask useful questions, "
            "and test ideas with patience. A simple cipher can hide a short message, but "
            "repeated patterns reveal information when enough text is available. "
        )
        plaintext = paragraph * 12
        ciphertext = vigenere(plaintext, "DOG")
        guessed_key, guessed_plaintext = break_vigenere_by_frequency(ciphertext, 3)
        self.assertEqual(guessed_key, "DOG")
        self.assertEqual(guessed_plaintext, plaintext)

    def test_frequency_attack_rejects_bad_key_length(self):
        with self.assertRaises(ValueError):
            break_vigenere_by_frequency("ABC", 0)


if __name__ == "__main__":
    unittest.main()
