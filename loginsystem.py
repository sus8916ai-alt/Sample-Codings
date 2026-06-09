import getpass

user = input("Enter your username: ")
password = getpass.getpass("Enter your password: ", stream=None)
if user == "admin" and password == "12345":
    print("Login successful!")
else:
    print("Login failed. Please check your username and password.")
