# import pass_checker, pass_maker

while True:
    print("""
=============================
=== Secure Password Thing ===
=============================
""")
    userInput = input("What would you like to do?\n[1] check your password\n[2] make secure password\n[q] quit program\nYour Choice: ")
    if userInput == "1":
        import pass_checker
    elif userInput == "2":
        import pass_maker
    elif userInput == "q":
        print("""
==================
=== Bye bye... ===
==================
""")
        break
    else:
        print("""
================================
=== Invalid Input, try again ===
================================
""")
        print("--------------------------------")
