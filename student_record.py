# This controls whether the program keeps running
running = True

# The program will keep running until running becomes False
while running:

    # Display the main menu for the student record system
    print("\n ====== STUDENT RECORD ======")
    print("1. Add student")
    print("2. View student")
    print("3. Exit")

    # Ask the user to choose an option from the menu
    user_choice = input("Enter a choice: ")

    # Check if the user selected option 1: Add student
    if user_choice == "1":

        # Ask the user to enter the student's name
        student_name = input("Enter a name: ")

        # Open students.txt in append mode ("a")
        # Append mode adds new data without deleting old data
        with open("students.txt", "a") as file:

            # Save the student's name into the file
            # \n moves the next student to a new line
            file.write(student_name + "\n")

        # Tell the user the student was saved successfully
        print("Student added")

    # Check if the user selected option 2: View students
    elif user_choice == "2":

        # Open students.txt in read mode ("r")
        # Read mode allows us to get data from the file
         with open("students.txt", "r") as file:

            # Read all the student names from the file
            student = file.read()

            # Display the student names on the screen
            print(student)

    # Check if the user selected option 3: Exit program
    elif user_choice == "3":

        # Display goodbye message
        print("Exit")

        # Change running to False to stop the while loop
        running = False