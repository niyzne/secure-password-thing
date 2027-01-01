import random, good_pass_cond

nums = "0123456789"
alpha = "abcdefghijklmnopqrstuvwxyz"
alphaCap = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
specialChar = "!@#$%^&*"

def makeRandomPass(length):
    randomList = [nums, alpha, alphaCap, specialChar]

    while True:
        generatedPass = ""

        while len(generatedPass) < length:
            charType = random.choice(randomList)
            randomChar = random.choice(charType)
            generatedPass += randomChar

        if good_pass_cond.is8Digits(generatedPass) and good_pass_cond.hasCapital(generatedPass) and good_pass_cond.specialSym(generatedPass) and good_pass_cond.containsNums(generatedPass):
            return generatedPass

def main():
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

if __name__ == "__main__":
    main()
