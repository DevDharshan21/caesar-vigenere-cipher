# Caesar and Vigenere Cipher Tool

## Objective and scope

This beginner Python project demonstrates two historical substitution ciphers. It encrypts and decrypts text with a Caesar shift or a Vigenere keyword, lists every Caesar-shift candidate, and demonstrates a basic frequency attack against Vigenere. The attack assumes the key length is known or has been estimated separately.

The project is for learning only. Caesar and Vigenere are not secure for protecting real information.

## Requirements

- Python 3.8 or later (standard library only)
- No third-party packages are needed

## Run the tools

Open PowerShell or a terminal in this folder.

```text
py cipher_tool.py
py vigenere_tool.py
```

The Caesar tool asks for a message and a mode: `E` encrypts, `D` decrypts, and `B` prints all 26 possible Caesar decryptions. Enter any whole-number shift; positive and negative values wrap around the alphabet.

The Vigenere tool asks for a message and a mode: `E` encrypts, `D` decrypts, and `A` runs a frequency attack. For encryption and decryption, use a non-empty key containing ASCII letters A-Z only. For the attack, enter a positive key length to try.

## Examples

Caesar encryption with message `Hello, Z9!` and shift `3` gives `Khoor, C9!`. Decrypting with the same shift gives `Hello, Z9!`.

Vigenere encryption with message `ATTACK AT DAWN` and key `LEMON` gives `LXFOPV EF RNHR`. Decrypting that ciphertext with `LEMON` gives `ATTACK AT DAWN`.

For the Vigenere frequency attack, choose mode `A`, provide ciphertext and a key length such as `3`. The program splits letters into key-position columns and chooses a Caesar shift for each column by comparing letter counts with typical English frequencies. It prints an estimated key and plaintext.

## Input and character handling

- Caesar shifts must be whole numbers; invalid menu choices and non-numeric shifts are rejected with a message.
- Vigenere keys must be non-empty and contain only ASCII letters A-Z; invalid keys are rejected with a message.
- ASCII uppercase and lowercase letters are encrypted while retaining their case.
- Spaces, punctuation, digits, and non-ASCII characters are copied through unchanged and do not consume a Vigenere key letter.
- Cipher functions can be imported without starting interactive prompts because each command-line entry point is protected by `if __name__ == "__main__"`.

## Frequency-attack limits

This is a simple educational frequency attack, not a guaranteed Vigenere solver. It needs a correct key length and works best with a long English message. A short message, text in another language, or a wrong key length can produce an incorrect key and unreadable plaintext. The demo illustrates that repeating-key Vigenere leaks statistical patterns; it does not implement Kasiski key-length estimation.

## Run the tests

The tests use Python's built-in `unittest` module:

```text
py -m unittest -v
```

The tests cover Caesar wraparound, case and punctuation handling, all 26 brute-force candidates, Vigenere round trips, invalid keys, and a frequency-attack example.

## Files

- `cipher_tool.py` — Caesar cipher and brute-force candidate listing
- `vigenere_tool.py` — Vigenere cipher and frequency-analysis demonstration
- `test_ciphers.py` — automated checks for the core functions
- `README.md` — usage, examples, scope, and limitations
