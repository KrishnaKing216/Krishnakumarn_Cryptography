"""
Nandan Krishnakumar
Cryptography - Galbraith Programming Logic and Design
3/14/26 12:19 AM
"""
from Caesar import Caesar
from Vigenere import Vigenere
from Scytale import Scytale

def getMessage(): #GETS MESSAGE TO ENCRYPT OR DECRYPT FROM USER
    while True:
        message = input("Enter your message (No numbers, spaces, or special characters!): ")
        if message.isalpha():
            break
        print("Message cannot have numbers or special charracters. Try again!\n")
    return message.upper()

def getCipher(): #GETS ENCRYPTION METHOD FROM USER
    while True:
        cipher = input("Which cipher are you using?: ")
        if cipher == "SCYTALE" or cipher == "VIGENERE" or cipher == "CAESAR":
            break
        print("Invalid cipher! Cipher choices: 'SCYTALE', 'VIGENERE', 'CAESAR'. Try again!\n")
    return cipher

def encrypt(message, cipher): #EXECUTES ENCRYPTION
    if cipher == "SCYTALE":
        colHeight = 0
        while True:
            try:
                colHeight = int(input("Enter the number of rows to use: "))
                break
            except ValueError:
                print("Whole numbers only. Try again!\n")
        msg = Scytale(message, colHeight)
        print(f"Encrypted message: {msg.scytale_encrypt()}")
    elif cipher == "VIGENERE":
        keyword = ""
        while True:
            keyword = input("Enter the keyword to use: ")
            if keyword.isalpha():
                break
            print("Invalid keyword. Only letters and no special characters. Try again!\n")
        msg = Vigenere(message, keyword)
        print(f"Encrypted message: {msg.vigenere_encrypt()}")
    elif cipher == "CAESAR":
        shift = 0
        while True:
            try:
                shift = int(input("Enter the shift to use: "))
                break
            except ValueError:
                print("Whole numbers only. Try again!\n")
        msg = Caesar(message, shift)
        print(f"Encrypted message: {msg.caesar_encrypt()}")
        
def decrypt(message, cipher): #EXECUTES DECRYPTION
    if cipher == "SCYTALE":
        colHeight = 0
        while True:
            try:
                colHeight = int(input("Enter the number of rows to use: "))
                break
            except ValueError:
                print("Whole numbers only. Try again!\n")
        msg = Scytale(message, colHeight)
        print(f"Decrypted message: {msg.scytale_decrypt()}")
    elif cipher == "VIGENERE":
        keyword = ""
        while True:
            keyword = input("Enter the keyword used: ")
            if keyword.isalpha():
                break
            print("Invalid keyword. Only letters and no special characters. Try again!\n")
        msg = Vigenere(message, keyword)
        print(f"Decrypted message: {msg.vigenere_decrypt()}")
    elif cipher == "CAESAR":
        shift = 0
        while True:
            try:
                shift = int(input("Enter the shift used: "))
                break
            except ValueError:
                print("Whole numbers only. Try again!\n")
        msg = Caesar(message, shift)
        print(f"Decrypted message: {msg.caesar_decrypt()}")

choice = None
while True:
    choice = input("Encryption or Decryption?: ")
    if choice == "ENCRYPTION" or choice == "DECRYPTION":
        break
    print("Invalid choice. Valid Options: 'ENCRYPTION', 'DECRYPTION'. Try again!\n")

if choice == "ENCRYPTION":
    encrypt(getMessage(), getCipher())
elif choice == "DECRYPTION":
    decrypt(getMessage(), getCipher())