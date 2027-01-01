def is8Digits(password):
    if len(password) >= 8:
        return True
    return False

def hasCapital(password):
    capital = 0
    passwordList = list(password)
    for character in passwordList:
        if character.isupper():
            capital += 1
    if capital == 0:
        return False
    return True

def specialSym(password):
    found = 0
    specialSym = ["!", "@", "#", "$", "%", "^", "&", "*"]
    for character in specialSym:
        if character in password:
            found += 1
    if found == 0:
        return False
    return True

def containsNums(password):
    numCount = 0
    passwordList = list(password)
    for character in passwordList:
        if character.isnumeric():
            numCount += 1
    if numCount == 0:
        return False
    return True
