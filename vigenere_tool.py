"""A case-preserving Vigenere tool with a simple frequency attack demo."""

from collections import Counter


ENGLISH_FREQUENCIES = (
    0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228,
    0.02015, 0.06094, 0.06966, 0.00153, 0.00772, 0.04025,
    0.02406, 0.06749, 0.07507, 0.01929, 0.00095, 0.05987,
    0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
    0.01974, 0.00074,
)


def _is_ascii_letter(char):
    return len(char) == 1 and ("A" <= char <= "Z" or "a" <= char <= "z")


def _validate_key(key):
    if not isinstance(key, str):
        raise TypeError("Key must be a string.")
    if not key or any(not _is_ascii_letter(char) for char in key):
        raise ValueError("Key must contain ASCII letters A-Z only and cannot be empty.")


def vigenere(text, key, decrypt=False):
    """Encrypt/decrypt ASCII letters; preserve case and pass other chars through."""
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    _validate_key(key)
    key = key.upper()
    result = []
    key_position = 0
    for char in text:
        if _is_ascii_letter(char):
            key_shift = ord(key[key_position % len(key)]) - ord("A")
            if decrypt:
                key_shift = -key_shift
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + key_shift) % 26 + base))
            key_position += 1
        else:
            result.append(char)
    return "".join(result)


def _best_caesar_decryption(cipher_letters):
    """Return the shift that best matches English letter frequencies."""
    count = len(cipher_letters)
    observed = Counter(ord(char.upper()) - ord("A") for char in cipher_letters)
    best_shift = 0
    best_score = float("inf")
    for shift in range(26):
        score = 0.0
        for plain_index, expected_frequency in enumerate(ENGLISH_FREQUENCIES):
            cipher_index = (plain_index + shift) % 26
            expected = expected_frequency * count
            actual = observed[cipher_index]
            if expected:
                score += (actual - expected) ** 2 / expected
        if score < best_score:
            best_shift, best_score = shift, score
    return best_shift


def break_vigenere_by_frequency(ciphertext, key_length):
    """Estimate a Vigenere key using English frequencies and a supplied key length.

    This educational attack works best with long English plaintexts. The key
    length is assumed known or estimated separately; short samples can be wrong.
    """
    if not isinstance(ciphertext, str):
        raise TypeError("Ciphertext must be a string.")
    if isinstance(key_length, bool) or not isinstance(key_length, int):
        raise TypeError("Key length must be a positive integer.")
    if key_length < 1:
        raise ValueError("Key length must be a positive integer.")
    letters = [char for char in ciphertext if _is_ascii_letter(char)]
    if len(letters) < key_length:
        raise ValueError("Ciphertext must contain at least as many ASCII letters as the key length.")

    guessed_key = []
    for column in range(key_length):
        column_letters = [char for index, char in enumerate(letters) if index % key_length == column]
        guessed_key.append(chr(_best_caesar_decryption(column_letters) + ord("A")))
    key = "".join(guessed_key)
    return key, vigenere(ciphertext, key, decrypt=True)


def read_key():
    while True:
        key = input("Enter a keyword using letters A-Z only: ").strip()
        try:
            _validate_key(key)
            return key
        except (TypeError, ValueError) as error:
            print(error)


def read_key_length():
    while True:
        try:
            value = int(input("Enter the key length to try (positive whole number): ").strip())
            if value < 1:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive whole number.")


def main():
    message = input("Enter a message: ")
    mode = input("Encrypt, decrypt, or frequency attack? (E/D/A): ").strip().upper()
    while mode not in {"E", "D", "A"}:
        print("Please enter E, D, or A.")
        mode = input("Encrypt, decrypt, or frequency attack? (E/D/A): ").strip().upper()

    if mode == "A":
        key_length = read_key_length()
        try:
            key, plaintext = break_vigenere_by_frequency(message, key_length)
        except (TypeError, ValueError) as error:
            print("Cannot run attack:", error)
            return
        print("Estimated key:", key)
        print("Estimated plaintext:", plaintext)
        print("This estimate can be wrong, especially for short text or an incorrect key length.")
        return

    key = read_key()
    print("Result:", vigenere(message, key, decrypt=(mode == "D")))


if __name__ == "__main__":
    main()
