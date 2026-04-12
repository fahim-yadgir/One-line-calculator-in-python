while True:
    print("enter a number for calculation (or type for stop)")

    user = input("<<<") 

    if user.lower() == "stop":
        break

    print(int(eval(user)))