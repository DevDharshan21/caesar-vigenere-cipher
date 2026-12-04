# Caesar and Vigenere Cipher Tool

A beginner Python project that demonstrates two classical ciphers. It can
encrypt and decrypt messages, and it can try every possible Caesar shift.

## Features

- Caesar cipher encryption and decryption
- Brute-force list of all 26 Caesar shifts
- Vigenere cipher encryption and decryption using a keyword
- Preserves spaces and punctuation

## Requirements

- Python 3

## How to run

Open a terminal in this folder.

Run the Caesar tool:

    py cipher_tool.py

Run the Vigenere tool:

    py vigenere_tool.py

Follow the prompts in the terminal.

## Example

Vigenere encryption:

- Message: `ATTACK AT DAWN`
- Keyword: `LEMON`
- Result: `LXFOPV EF RNHR`

Decrypting `LXFOPV EF RNHR` with the keyword `LEMON` returns `ATTACK AT DAWN`.

## Learning note

These classical ciphers are useful for learning about encryption, but they are
not secure for protecting real information. This project is for educational
demonstration only.