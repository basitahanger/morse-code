# MORSE//CODE

A simple command-line application that converts English text into International Morse Code. It is written in plain Python with no external libraries and is meant to be easy to read, modify and learn from.

## Features

- Converts letters A-Z (lowercase input is converted to uppercase automatically)
- Converts digits 0-9
- Supports common punctuation: `. , ? ' ! / ( ) & : ; + - " = @`
- Separates Morse letters with spaces and words with `/`
- Shows unsupported characters as `#` and lists them, instead of crashing
- Handles empty input with a friendly message

## Example

Input:

```
HELLO WORLD
```

Output:

```
.... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

Sample session:

```
==================================================
            MORSE//CODE
     Text to Morse Code Converter
==================================================

Enter a text message: Hello World

Original text: Hello World
Morse code:    .... . .-.. .-.. --- / .-- --- .-. .-.. -..
```

## Project Structure

```
morse-code/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Technologies Used

- Python 3 (standard library only)

## Installation

1. Install [Python 3](https://www.python.org/downloads/) if you do not have it.
2. Clone or download this repository:

```
git clone https://github.com/<your-username>/morse-code.git
cd morse-code
```

No packages need to be installed. `requirements.txt` is included only to show that there are no dependencies.

## How to Run

```
python main.py
```

On some systems you may need to use `python3 main.py` instead. Type your message when prompted and press Enter.

## How the Conversion Works

1. The text is converted to uppercase.
2. The text is split into words.
3. Each character in a word is looked up in a dictionary of Morse patterns.
4. The patterns of one word are joined with spaces.
5. The words are joined with ` / `.

For example, `SOS HI` becomes `... --- ... / .... ..`.

## Main Parts of the Code

**`MORSE_CODE_DICT`** is a Python dictionary where each key is a character (such as `"A"` or `"5"`) and each value is its Morse pattern (such as `".-"`). Looking up a character is a single dictionary access.

**`text_to_morse(text)`** takes a string and returns the Morse code as a string. It does not print anything, which keeps it easy to test and reuse.

**`find_unsupported_characters(text)`** returns the characters in the input that have no Morse mapping, so the program can tell the user about them.

**`main()`** shows the welcome message, asks for input, calls `text_to_morse()`, and prints the original text and the Morse result. It also handles empty input.

## Future Improvements

- Convert Morse code back into text
- Keep asking for new messages until the user quits
- Read input from a text file
- Play the Morse code as sound
- Add automated tests
