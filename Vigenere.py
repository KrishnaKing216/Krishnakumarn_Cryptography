class Vigenere: #CREATES A PLACE TO PERFORM ALL VIGENERE CIPHER OPERATIONS ON THE INPUTTED MESSAGE
    
    alpha = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",\
    "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    
    def __init__(self, message, keyword): #CONSTRUCTOR THAT ASIGNS THE INPUTTED MESSAGE AND INPUTTED KEYWORD TO THE VIGENERE CLASS
        self.message = message
        self.keyword = keyword.upper()
        
    def vigenere_encrypt(self): #ENCRYPTS THE GIVEN MESSAGE IN VIGENERE CIPHER SIMILAR TO CAESAR CIPHER, BUT EACH LETTER HAS A DIFFERENT SHIFT BASED ON THE CORRESPONDING LETTER IN THE KEYWORD. KEYWORD LETTERS ARE CYCLED IN SYNC WITH THE MESSAGE LETTERS. ONCE IT REACHES THE END OF THE KEYWORD, IT CYCLES BACK UNTIL THE FULL MESSAGE IS ENCRYPTED
        msg_list = list(self.message)
        keyword_slice = list(self.keyword)
        keywordIndex = -1
        for i, character in enumerate(msg_list):
            keywordIndex = (keywordIndex + 1) % len(keyword_slice)
            shift = Vigenere.alpha.index(keyword_slice[keywordIndex])
            try:
                msg_list[i] = Vigenere.alpha[Vigenere.alpha.index(character)+shift]
            except IndexError:
                distance = (len(Vigenere.alpha)-1) - Vigenere.alpha.index(character)
                msg_list[i] = Vigenere.alpha[shift-distance-1]
        return "".join(msg_list)
    
    def vigenere_decrypt(self): #DECRYPTS THE GIVEN MESSAGE IN VIGENERE CIPHER SIMILAR TO CAESAR CIPHER, BUT EACH LETTER HAS A DIFFERENT SHIFT BASED ON THE CORRESPONDING LETTER IN THE KEYWORD. KEYWORD LETTERS ARE CYCLED IN SYNC WITH THE MESSAGE LETTERS. ONCE IT REACHES THE END OF THE KEYWORD, IT CYCLES BACK UNTIL THE FULL MESSAGE IS DECRYPTED
        msg_list = list(self.message)
        keyword_slice = list(self.keyword)
        keywordIndex = -1
        for i, character in enumerate(msg_list):
            keywordIndex = (keywordIndex + 1) % len(keyword_slice)
            shift = Vigenere.alpha.index(keyword_slice[keywordIndex])
            try:
                msg_list[i] = Vigenere.alpha[Vigenere.alpha.index(character)-shift]
            except IndexError:
                distance = (len(Vigenere.alpha)-1) - Vigenere.alpha.index(character)
                msg_list[i] = Vigenere.alpha[shift-distance-1]
        return "".join(msg_list)