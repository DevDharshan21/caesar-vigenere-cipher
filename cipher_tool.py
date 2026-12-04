def caesar(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            position = ord(char) - ord("A")
            shifted_position = (position + shift) % 26
            result += chr(shifted_position + ord("A"))
        else:
            result += char

    return result


message = input("Enter a message: ").upper()
mode = input("Encrypt, decrypt, or brute force? (E/D/B): ").strip().upper()

if mode == "B":
    for shift in range(26):
        print("Shift", shift, ":", caesar(message, shift))
else:
    shift = int(input("Enter a shift number (0-25): "))

    if mode == "D":
        shift = -shift

    print("Result:", caesar(message, shift))