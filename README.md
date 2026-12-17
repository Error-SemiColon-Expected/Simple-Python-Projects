# Simple Python Projects

A collection of small, beginner-friendly command-line Python programs. Each script is self-contained, runs in the terminal, and lets you repeat the task as many times as you like before exiting.

## Projects

| Project | File | Description |
|---|---|---|
| Password Generator | `Password_Generator.py` | Generates random passwords (8-16 characters) from letters, digits, and special characters of your choice |
| QR Code Generator | `QR_Code_Generator.py` | Turns any URL into a QR code and saves it as a PNG image |
| String Converter | `String_Converter.py` | Converts a string into ASCII, binary, hexadecimal, and octal values |
| Temperature Converter | `Temperature_Converter.py` | Converts between Celsius, Fahrenheit, and Kelvin |

## Requirements

- **Python 3.10 or newer** (the scripts use `match` statements)
- Only the QR Code Generator needs an external package

## Usage

Run any script from the repository folder:

```bash
python Password_Generator.py
python QR_Code_Generator.py
python String_Converter.py
python Temperature_Converter.py
```

## Project Details

### Password Generator
- Choose a length from 8 to 16 characters.
- Choose whether to include letters, digits, and special characters (`!@#$%^&*()-_=+[]{};:,.<>?`).
- At least one character type must be selected.
- Keeps a running count of passwords generated in the session.

```
Enter password length (8 - 16): 12
Include letters? (Y|N): Y
Include Digits? (Y|N): Y
Include Special Characters? (Y|N): N
Your randomly generated password is: b0NjouRAt0u5
```

### QR Code Generator
- Enter any URL and a file name.
- The QR code is saved as `<file name>.png` in the current folder.

### String Converter
- Enter any text, including symbols and spaces.
- Prints the ASCII code, binary, hexadecimal, and octal value of each character.

```
Enter a string of any character to convert: Bonjour Le Monde!
ASCII: [66, 111, 110, 106, 111, 117, 114, 32, 76, 101, 32, 77, 111, 110, 100, 101, 33]
Binary: ['0b1000010', '0b1101111', '0b1101110', '0b1101010', '0b1101111', '0b1110101', '0b1110010', '0b100000', '0b1001100', '0b1100101', '0b100000', '0b1001101', '0b1101111', '0b1101110', '0b1100100', '0b1100101', '0b100001']
Hexadecimal: ['0x42', '0x6f', '0x6e', '0x6a', '0x6f', '0x75', '0x72', '0x20', '0x4c', '0x65', '0x20', '0x4d', '0x6f', '0x6e', '0x64', '0x65', '0x21']
Octal: ['0o102', '0o157', '0o156', '0o152', '0o157', '0o165', '0o162', '0o40', '0o114', '0o145', '0o40', '0o115', '0o157', '0o156', '0o144', '0o145', '0o41']
```

### Temperature Converter
- Pick the starting unit (C, F, or K) and enter a value.
- Shows the equivalent in all three units, rounded to two decimal places.

```
Enter unit of temperature to convert (C|F|K): C
Enter the temperature to convert: 100
Temperature in Celsius:    100.0 °C
Temperature in Fahrenheit: 212.00 °F
Temperature in Kelvin:     373.15 K
```

## Concepts Practiced

- Loops and input validation
- `match` / `case` statements
- Exception handling (`try` / `except`)
- List comprehensions
- f-string formatting
- Working with libraries like `random`, `string`, and `qrcode`
