password = "password123"
length=len(password)
if length>=8 and password.isalnum() and not password.isdigit() and not password.isalpha():
    print("password is strong.")
else:
    print("password is weak.")