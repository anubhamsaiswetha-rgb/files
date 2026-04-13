username = input("enter username: ")
password = input("enter password: ")
if username == "admin":
    if password == "1234":
        print("login successful")
    else:
        print("incorrect password")
else:
    print("invalid username")