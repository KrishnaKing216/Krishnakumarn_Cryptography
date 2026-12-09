from math import ceil #MATH MODULE FOR CEIL FUNCTION FOR ROUNDING

class Scytale: #CREATES A PLACE TO PERFORM ALL CAESAR CIPHER OPERATIONS ON THE INPUTTED MESSAGE
    
    def __init__(self, message, colHeight): #CONSTRUCTOR THAT ASIGNS THE INPUTTED MESSAGE AND INPUTTED COLUMN HEIGHT TO THE SCYTALE CLASS
        self.message = message
        self.colHeight = colHeight
        self.isEven = (len(message)) % colHeight == 0
        self.rowLength = ceil(len(message)/colHeight) #From Claude AI - Used to always round up the length of each row regardless of whether message is even or odd
        
    def scytale_encrypt(self): #ENCRYPTS THE GIVEN MESSAGE IN SCYTALE CIPHER ACCORDING TO THE COLUMN HEIGHT PROVIDED. PERFORMS DIFFERENT OPERATIONS FOR EVEN AND UNEVEN FITTING MESSAGES WITH THE isEven BOOL. IF IT IS EVEN, LIST SLICING IS USED IN A LIST COMPREHENSION ACCORDING TO THE DIMENSIONS OF THE "CYLINDER"/ARRAY. THEN THE LIST COMPREHENSION IS READ DOWN AND ATTACHED TO THE RETURN STRING. IF THE MESSAGE IS UNEVEN, '@' IS PLACED IN STRATEGIC LOCATIONS BASED ON THE NUMBER OF EMPTY SPACES, CALCULATED BY THE DIFFERENCE BETWEEN THE NUMBER OF SPACES IN THE ARRAY AND THE LENGTH OF THE MESSAGE. ENCRYPTED MESSAGE CONSTRUCTION IS THE SAME
        msg_list = list(self.message)
        if self.isEven:
            reader = [msg_list[(self.rowLength*(i-1)):(self.rowLength*i)] for i in range(1, (self.colHeight+1))]
            encryption = ""
            for i in range(self.rowLength):
                for j in range(self.colHeight):
                    encryption += reader[j][i]
            return encryption
        else:
            extra_spaces = (self.colHeight*self.rowLength) - len(self.message)
            for i in range(extra_spaces):
                msg_list.insert((len(msg_list)-(self.rowLength*i)), "@")
            reader = [msg_list[(self.rowLength*(i-1)):(self.rowLength*i)] for i in range(1, (self.colHeight+1))]
            encryption = ""
            for i in range(self.rowLength):
                for j in range(self.colHeight):
                    if reader[j][i] != "@":
                        encryption += reader[j][i]
            return encryption
            
    def scytale_decrypt(self): #DECRYPTS THE GIVEN MESSAGE IN SCYTALE CIPHER ACCORDING TO THE COLUMN HEIGHT PROVIDED. PERFORMS DIFFERENT OPERATIONS FOR EVEN AND UNEVEN FITTING MESSAGES WITH THE isEven BOOL. IF IT IS EVEN, LIST SLICING IS USED IN A LIST COMPREHENSION ACCORDING TO THE DIMENSIONS OF THE "CYLINDER"/ARRAY. THEN THE LIST COMPREHENSION IS READ DOWN AND ATTACHED TO THE RETURN STRING. IF THE MESSAGE IS UNEVEN, '@' IS PLACED IN STRATEGIC LOCATIONS BASED ON THE NUMBER OF EMPTY SPACES, CALCULATED BY THE DIFFERENCE BETWEEN THE NUMBER OF SPACES IN THE ARRAY AND THE LENGTH OF THE MESSAGE. ENCRYPTED MESSAGE CONSTRUCTION IS THE SAME
        msg_list = list(self.message)
        if self.isEven:
            reader = [msg_list[(self.colHeight*(i-1)):(self.colHeight*i)] for i in range(1, (self.rowLength+1))]
            decryption = ""
            for i in range(self.colHeight):
                for j in range(self.rowLength):
                    decryption += reader[j][i]
            return decryption
        else:
            extra_spaces = (self.colHeight*self.rowLength) - len(self.message)
            for i in range(extra_spaces):
                msg_list.append("@")
            reader = [msg_list[(self.colHeight*(i-1)):(self.colHeight*i)] for i in range(1, (self.rowLength+1))]
            decryption = ""
            for i in range(self.colHeight):
                for j in range(self.rowLength):
                    if reader[j][i] != "@":
                        decryption += reader[j][i]
            return decryption