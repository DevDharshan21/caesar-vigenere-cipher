def vigenere(text, key, decrypt=False):
    text = text.upper()
    key = key.upper()
    result = ""
    key_position = 0

    for char in text:
        if char.isalpha():
            shift = ord(key[key_position % len(key)]) - ord("A")

            if decrypt:
                shift = -shift

            position = ord(char) - ord("A")
            new_position = (position + shift) % 26
            result += chr(new_position + ord("A"))
            key_position += 1
        else:
            result += char

    return result


message = input("Enter a message: ")
key = input("Enter a keyword using letters only: ")
mode = input("Encrypt or decrypt? (E/D): ").strip().upper()

if mode == "D":
    print("Result:", vigenere(message, key, decrypt=True))
else:
    print("Result:", vigenere(message, key))