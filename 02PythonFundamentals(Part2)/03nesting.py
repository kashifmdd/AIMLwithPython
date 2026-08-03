username = input("Enter Username: ")
password = input("Enter Password: ")

if(username == "admin" and password == "pass"):
    print("success")
else:
    if(username != "admin"):
        print("Wrong Username")
    else:
        print("Wrong Password")