# Demo only: intentionally insecure login (for security review)
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "12345":
    print("Login successful")
else:
    print("Wrong details")
