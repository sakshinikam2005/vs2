def login():
    username=input("Enter user name")
    password=input("Enter password")
    if username == "admin" and password =="1234":
        print("login success")
    else:
        print("login unsuccess")
