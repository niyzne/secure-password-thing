import random
# =============================
# === File Work In progress ===
# =============================

nums = "0123456789"
alpha = "abcdefghijklmnopqrstuvwxyz"
alphaCap = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
specialChar = "!@#$%^&*"

def makeRandomPass(length):
    randomList = [nums, alpha, alphaCap, specialChar]

    generatedPass = ""

    while len(generatedPass) < length:
        charType = random.choice(randomList)
        randomChar = random.choice(charType)
        generatedPass += randomChar
    return generatedPass

while True:
    print("""
================================
=== Generate Secure Password ===
================================
""")
    length = input("Enter password Length you want (at least 8 characters): ")
    if length.isnumeric():
        length = int(length)
        if length < 8:
            print("Password Length Not Enough")
        else:
            generatedPassword = makeRandomPass(length)
            print(f"Your randomly generated password is: {generatedPassword}")
            break
    else:
        print("please enter a integer number")
