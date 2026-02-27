import random

print("Welcome to the Math Game!")
print("You will be given 10 random math problems (addition, subtraction, and multiplication).")
print("Try to answer them correctly!\n")

# Initialize score and question count
score = 0
num_questions = 10

# Game loop for asking questions
for i in range(num_questions):
    # Randomly choose an operation
    operation = random.choice(['+', '-', '*'])
    num1 = random.randint(1, 10)  # Random number between 1 and 10
    num2 = random.randint(1, 10)  # Random number between 1 and 10

    # Calculate the correct answer based on the operation
    if operation == '+':
        correct_answer = num1 + num2
        question = f"What is {num1} + {num2}?"
    elif operation == '-':
        correct_answer = num1 - num2
        question = f"What is {num1} - {num2}?"
    else:  # operation == '*'
        correct_answer = num1 * num2
        question = f"What is {num1} * {num2}?"

    # Prompt the user for an answer
    user_answer = input(question + " ")

    # Validate the input
    try:
        user_answer = int(user_answer)

        if user_answer == correct_answer:
            print("Correct!\n")
            score += 1
        else:
            print(f"Incorrect! The correct answer was {correct_answer}.\n")

    except ValueError:
        print("Invalid input! Please enter a valid integer.\n")

# Final score and feedback
print("Game over! Here are your results:")
print(f"You answered {score} out of {num_questions} questions correctly.")
percentage_score = (score / num_questions) * 100
print(f"Your score percentage is: {percentage_score:.2f}%")

# Give feedback on performance
if score == num_questions:
    print("Outstanding! You're a math genius!")
elif score >= 7:
    print("Great job! Keep practicing to improve even further.")
elif score >= 4:
    print("Not bad! With a little more practice, you'll get better.")
else:
    print("Keep trying! Math can be challenging, but practice makes perfect.")

# Thank the player for playing
print("\nThank you for playing the Math Game! See you next time!")