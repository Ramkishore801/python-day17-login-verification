username = input("Enter username: ")
password = input("Enter password: ")

file = open("users.txt", "r")

saved_username = file.readline().strip()
saved_password = file.readline().strip()

file.close()

if username == saved_username and password == saved_password:
    print("Login successful")
else:
    print("Invalid login")
