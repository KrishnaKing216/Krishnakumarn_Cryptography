class Caesar: #CREATES A PLACE TO PERFORM ALL CAESAR CIPHER OPERATIONS ON THE INPUTTED MESSAGE
    alpha = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L",\
    "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    
    def __init__(self, message, shift): #CONSTRUCTOR THAT ASIGNS THE INPUTTED MESSAGE AND INPUTTED SHIFT TO THE CAESAR CLASS
        self.message = message
        self.shift = shift
        
    def caesar_encrypt(self): #ENCRYPTS THE GIVEN MESSAGE IN CAESAR CIPHER WITH THE GIVEN SHIFT BY MOVING ALL THE LETTERS OF THE MESSAGE OVER BY THE SHIFT. EXCEPTION FOR THE IndexError MOVES THE LETTER THE AMOUNT OF SPACES FROM THE BEGINNING OF THE ALPHABET IT IS FROM THE END OF THE ALPHABET
        msg_list = list(self.message)
        for i, character in enumerate(msg_list):
            try:
                msg_list[i] = Caesar.alpha[Caesar.alpha.index(character)+self.shift]
            except IndexError:
                distance = (len(Caesar.alpha)-1) - Caesar.alpha.index(character)
                msg_list[i] = Caesar.alpha[self.shift-distance-1]
        return "".join(msg_list)
        
    def caesar_decrypt(self): #ENCRYPTS THE GIVEN MESSAGE IN CAESAR CIPHER WITH THE GIVEN SHIFT BY MOVING ALL THE LETTERS OF THE MESSAGE BACK BY THE SHIFT. EXCEPTION FOR THE IndexError MOVES THE LETTER THE AMOUNT OF SPACES FROM THE END OF THE ALPHABET IT IS FROM THE BEGINNING OF THE ALPHABET
        msg_list = list(self.message)
        for i, character in enumerate(msg_list):
            try:
                msg_list[i] = Caesar.alpha[Caesar.alpha.index(character)-self.shift]
            except IndexError:
                distance = Caesar.alpha.index(character)
                msg_list[i] = Caesar.alpha[self.shift-distance-1]
        return "".join(msg_list)