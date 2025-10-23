def valid_email(email):
    if "@" and "." in email:
        return True
    else:
        return False
    
def email(ending_note):
    if ".org" or ".net" or ".ng" in ending_note:
        return True
    else:
        return False
    
def length(email):
    for char in email:
        if len (email) >= 6:
            return True 
        else:
            return False

def special_characters(email):
    special_characters = "!@#$%^&*()-_=+[]{}|;:'.<>?/.org|.net|.ng"
    for char in email:
        if char in special_characters:
            return True
        else:
            return False   

def login(Email):
    if valid_email(Email) == True and email(Email) == True and length(Email) == True and special_characters(Email) == True:
        return True
    else:
        return False