correct_password = "omolara"
attempts = 0
success = False
while attempts < 3:
    user_password = input("Enter your password: ")
    if user_password == correct_password:
        print("Access granted")
        success = True
        break
    else:
        print("Wrong password")
        attempts = attempts + 1
if success == False:
    print("Account locked")
        
