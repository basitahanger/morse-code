"""
MORSE//CODE - a simple text-to-Morse-code converter.

Type some English text and the program prints it as International Morse Code.
Letters are separated by spaces and words are separated by " / ".
"""

# Each character maps to its International Morse Code pattern.
# A dot is "." and a dash is "-".
MORSE_CODE_DICT = {
    # Letters
    "A": ".-",    "B": "-...",  "C": "-.-.",  "D": "-..",   "E": ".",
    "F": "..-.",  "G": "--.",   "H": "....",  "I": "..",    "J": ".---",
    "K": "-.-",   "L": ".-..",  "M": "--",    "N": "-.",    "O": "---",
    "P": ".--.",  "Q": "--.-",  "R": ".-.",   "S": "...",   "T": "-",
    "U": "..-",   "V": "...-",  "W": ".--",   "X": "-..-",  "Y": "-.--",
    "Z": "--..",

    # Digits
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",

    # Punctuation
    ".": ".-.-.-",   # period
    ",": "--..--",   # comma
    "?": "..--..",   # question mark
    "'": ".----.",   # apostrophe
    "!": "-.-.--",   # exclamation mark
    "/": "-..-.",    # slash
    "(": "-.--.",    # opening parenthesis
    ")": "-.--.-",   # closing parenthesis
    "&": ".-...",    # ampersand
    ":": "---...",   # colon
    ";": "-.-.-.",   # semicolon
    "+": ".-.-.",    # plus
    "-": "-....-",   # minus / hyphen
    '"': ".-..-.",   # quotation mark
    "=": "-...-",    # equals sign
    "@": ".--.-.",   # at sign
}

# Shown in the output in place of any character we cannot convert.
UNSUPPORTED_MARKER = "#"


def text_to_morse(text):
    """Convert a string of text to Morse code and return it as a string.

    - Letters are separated by a single space.
    - Words are separated by " / ".
    - Unsupported characters become "#" so the program never crashes.
    """
    # Morse code has no lowercase letters, so convert everything to uppercase.
    text = text.upper()

    # split() breaks the text into words and ignores extra spaces or tabs.
    words = text.split()

    morse_words = []
    for word in words:
        morse_letters = []
        for character in word:
            if character in MORSE_CODE_DICT:
                morse_letters.append(MORSE_CODE_DICT[character])
            else:
                # Not in the dictionary, so use a placeholder instead of crashing.
                morse_letters.append(UNSUPPORTED_MARKER)
        # Join the letters of one word with spaces.
        morse_words.append(" ".join(morse_letters))

    # Join the words with " / " to show the gaps between them.
    return " / ".join(morse_words)


def find_unsupported_characters(text):
    """Return a list of the unique characters in text that have no Morse code."""
    unsupported = []
    for character in text.upper():
        # Spaces are fine because they just separate words.
        if character.isspace():
            continue
        if character not in MORSE_CODE_DICT and character not in unsupported:
            unsupported.append(character)
    return unsupported


def main():
    """Run the program: show a welcome message, read input and print the result."""
    print("=" * 50)
    print("            MORSE//CODE")
    print("     Text to Morse Code Converter")
    print("=" * 50)

    user_text = input("\nEnter a text message: ").strip()

    # Handle empty input without crashing.
    if user_text == "":
        print("\nYou did not enter any text. Please run the program again.")
        return

    morse_result = text_to_morse(user_text)

    print("\nOriginal text:", user_text)
    print("Morse code:   ", morse_result)

    # Let the user know if some characters could not be converted.
    unsupported = find_unsupported_characters(user_text)
    if unsupported:
        print("\nNote: these characters are not supported and were shown as '#':")
        print(" ".join(unsupported))


if __name__ == "__main__":
    main()
