import good_pass_cond

def missingDetails(password):
    print("""
================================
===== Password Is Insecure =====
=== Missing Password Details ===
================================
""")
    if not good_pass_cond.is8Digits(password):
        print(f"password ({password}) isn't 8 or more characters")
    if not good_pass_cond.hasCapital(password):
        print(f"password ({password}) doesnt has capital case letters")
    if not good_pass_cond.specialSym(password):
        print(f"password ({password}) doesnt has special symbols")
    if not good_pass_cond.containsNums(password):
        print(f"password ({password}) doesnt has numbers")

def checkAmount(checkCount, password):
    if checkCount == 4:
        print(f"Your Password: {password}")
        print("""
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

def main():
    while True:
        check = 0
        print("""
=================================
=== Create and Check Password ===
=================================
    """)
        password = input("Enter password: ")
        if good_pass_cond.is8Digits(password):
            check += 1
        if good_pass_cond.hasCapital(password):
            check += 1
        if good_pass_cond.specialSym(password):
            check += 1
        if good_pass_cond.containsNums(password):
            check += 1
        if checkAmount(check, password):
            break

if __name__ == "__main__":
    main()
