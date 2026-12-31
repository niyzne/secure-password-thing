def is12Digits(password):
    if len(password) >= 12:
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

def missingDetails(password):
    print("""
================================
===== Password Is Insecure =====
=== Missing Password Details ===
================================
""")
    if not is12Digits(password):
        print(f"password ({password}) isn't 12 or more characters")
    if not hasCapital(password):
        print(f"password ({password}) doesnt has capital case letters")
    if not specialSym(password):
        print(f"password ({password}) doesnt has special symbols")
    if not containsNums(password):
        print(f"password ({password}) doesnt has numbers")

def checkAmount(checkCount, password):
    if checkCount == 4:
        print("Your Password: {password}")
        print(f"""
=========================
=== all Checks Passed ===
==== Password Secure ====
=========================
""")
        print("-----------------------------------")
        return True
    else:
        missingDetails(password)
        return False

while True:
    check = 0
    print("""
=================================
=== Create and Check Password ===
=================================
""")
    password = input("Enter password: ")
    if is12Digits(password):
        check += 1
    if hasCapital(password):
        check += 1
    if specialSym(password):
        check += 1
    if containsNums(password):
        check += 1
    if checkAmount(check, password):
        break
