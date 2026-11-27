def check_login():

    correct_user = "admin123"
    correct_pass = "Secure@2025"

    #checks each username and password until ithets to the third try

    for attempt in range(4):

        #The user's username and password

        if attempt == 3:
            print("Account Locked")
        user_input = input("Enter a username: ")
        pass_input = input("Enter a password: ")

        #If the passwoed length is less than 8, password must be 8 ch

        if len(pass_input) < 8:
            print("Password must be 8 characters")

            #else login succesful

        elif user_input == correct_user and pass_input == correct_pass:
            print("Login Successful")
            break
        elif user_input != correct_user:
            print("Invalid Username")
        elif pass_input != correct_pass:
            print("Invalid Password")

        #if user_input != correct_user:
           # print("Invalid Username")
           
        if attempt == 3 and user_input != correct_user and pass_input != correct_pass:
            print("Account Locked")
            break
        
        if user_input != correct_user and pass_input != correct_pass:
            print("Invalid Username and Password")



check_login()

    
   


