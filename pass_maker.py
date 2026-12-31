# =============================
# === File Work In progress ===
# =============================

nums = "0123456789"
alpha = "abcdefghijklmnopqrstuvwxyz"
alphaCap = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
specialChar = "!@#$%^&*"

def makeRandomPass(length):
    # print("hello")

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
            makeRandomPass(length)
            break
    else:
        print("please enter a integer number")
