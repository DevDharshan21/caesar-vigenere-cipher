"""A small, case-preserving Caesar cipher command-line tool."""


def _validate_shift(shift):
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise TypeError("Shift must be an integer.")


def caesar(text, shift):
    """Shift ASCII letters by any integer; preserve case and other characters."""
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    _validate_shift(shift)
    result = []
    for char in text:
        if "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        elif "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        else:
            result.append(char)
    return "".join(result)


def brute_force(text):
    """Return all 26 Caesar-shift candidates as (shift, candidate) pairs."""
    return [(shift, caesar(text, shift)) for shift in range(26)]


def read_shift(prompt="Enter an integer shift (any whole number): "):
    """Read a numeric shift, reporting invalid input without a traceback."""
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Please enter a whole number, such as 3 or -3.")


def main():
    message = input("Enter a message: ")
    mode = input("Encrypt, decrypt, or brute force? (E/D/B): ").strip().upper()
    while mode not in {"E", "D", "B"}:
        print("Please enter E, D, or B.")
        mode = input("Encrypt, decrypt, or brute force? (E/D/B): ").strip().upper()

    if mode == "B":
        for shift, candidate in brute_force(message):
            print(f"Shift {shift:2}: {candidate}")
        return

    shift = read_shift()
    if mode == "D":
        shift = -shift
    print("Result:", caesar(message, shift))


if __name__ == "__main__":
    main()
