# python quiz game

# create a tuple of questions.
questions = (
    "What is the capital of lagos state?",
    "which state is the largest in nigeria?",
    "what is the capital of abuja?",
    "which state is known as the sunshine state?",
    "what is the capital of imo state?"
)

# create a tuple of options for each question.
options = (
    ("a. abuja", "b. lagos", "c. port harcourt", "d. benin city"),
    ("a. lagos", "b. rivers", "c. Niger", "d. oyo"),
    ("a. abuja", "b. lagos", "c. port harcourt", "d. ondo"),
    ("a. abuja", "b. lagos", "c. ondo", "d. benin city"),
    ("a. Niger", "b. lagos", "c. port harcourt", "d. owerri")
)

# create a tuple of answers for each question and store them in a variable called answers.
answers = ("a", "c", "b ", "c", "d")

# create an empty list to store the user's guesses and a variable to keep track of the score.
guesses = []
score = 0

# loop through each question and its options.
for question_num, question in enumerate(questions):
    # print the question and options for the user to see and pick their choice from.
    print("-------------------------")
    print(question)

    # use a loop to iterate through the options for each question and print them out.
    for option in options[question_num]:
        print(option)

    # ask the user to enter their guess and store it in the guesses list.
    while True:
        guess = input("Enter (a, b, c, d): ").strip().lower()
        if guess in ("a", "b", "c", "d"):
            break
        print("Invalid input. Please enter a, b, c, or d.")

    guesses.append(guess)

    # use an if statement to check if the user's guess is equal to the correct answer.
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer.")

# print the final score after all questions are answered.
print(f"\nYour final score: {score}/{len(questions)}")

