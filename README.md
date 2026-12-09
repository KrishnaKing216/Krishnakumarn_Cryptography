# Classical Cryptography Toolkit (Python)

A command-line Python project that encrypts and decrypts alphabetic messages using three classical ciphers: **Caesar**, **Vigenère**, and **Scytale**[cite: 6, 7, 8, 9]. Created for a Programming Logic and Design cryptography assignment[cite: 7].

## Features

* **Caesar Cipher (`Caesar.py`)**: Shifts each letter by a fixed integer key with wrap-around indexing across the alphabet[cite: 6].
* **Vigenère Cipher (`Vigenere.py`)**: Applies a repeating alphabetic keyword where each character determines a dynamic shift across the message[cite: 9].
* **Scytale Cipher (`Scytale.py`)**: Transposes text using a grid/column-height layout, handling both evenly fitting messages and uneven lengths with padding markers[cite: 8].
* **Interactive CLI (`main.py`)**: Prompts the user to choose encryption or decryption, validate alphabetic message/keyword inputs, select a cipher, and supply the corresponding key or row count[cite: 7].

## Project Structure

* `main.py` — Entry point and interactive command-line interface with input validation[cite: 7].
* `Caesar.py` — `Caesar` class implementing `caesar_encrypt()` and `caesar_decrypt()`[cite: 6].
* `Vigenere.py` — `Vigenere` class implementing `vigenere_encrypt()` and `vigenere_decrypt()`[cite: 9].
* `Scytale.py` — `Scytale` class implementing `scytale_encrypt()` and `scytale_decrypt()`[cite: 8].

## How to Run

Make sure all four `.py` files are in the same directory, then run[cite: 6, 7, 8, 9]:

```bash
python main.py
```

### Example Prompts & Input Rules

* **Mode**: Enter `ENCRYPTION` or `DECRYPTION`[cite: 7].
* **Message**: Letters only (`A–Z` / `a–z`) with no spaces, numbers, or punctuation; inputs are automatically converted to uppercase[cite: 7].
* **Cipher**: Enter `CAESAR`, `VIGENERE`, or `SCYTALE`[cite: 7].
* **Parameters**:
  * **Caesar**: Whole number shift value[cite: 7].
  * **Vigenère**: Alphabetic keyword (letters only)[cite: 7].
  * **Scytale**: Whole number of rows/columns (`colHeight`)[cite: 7, 8].

## Requirements

* Python 3.x (uses only the Python standard library, including `math.ceil`)[cite: 8].

## Author

Nandan Krishnakumar[cite: 7]
