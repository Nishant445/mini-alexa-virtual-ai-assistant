# Mini Alexa: an offline, rule-based terminal assistant.
# Standard library modules for date, time and random selection.
import datetime
import random

print("MINI-ALEXA - VIRTUAL ASSISTANT")
assistant_name = "Alexa"
print(f"Hello! I am {assistant_name}")


# Ask for a non-empty name before starting the session.
def get_user_name():
    while True:
        name = input("Enter user name:").strip()
        if name == "":
            print("Please enter a valid name.")
        else:
            return name


# Keep the name in memory for personalized responses during this session.
user_name = get_user_name()
print(f"Hello {user_name}, nice to meet you!")
print("Type 'help' to see available commands.")


# List all available commands so the user can discover each feature.
def show_help():
    print("--------------AVAILABLE COMMANDS---------------------")
    print(" ")
    print("-----------GENERAL COMMANDS------")
    print("hello - Greet the user")
    print("help - Display Available Commands")
    print(" ")
    print("------------Utility Commands--------")
    print("date - Display the current date")
    print("Time - Display the current time")
    print("Calculator - Peform mathematical Calculations")
    print(" ")
    print("------------ENTERTAINMENT COMMANDS---------")
    print("quote - Display a motivational quote")
    print("joke - Tell a random joke")
    print("game - Play the number guessing game.")
    print("fact - Display an interesting fact")
    print(" ")
    print("---------AI DEMONSTRATION----------")
    print("recommend - Get a time-based activity recommendation")
    print("perceptron - Run an AI perceptron demonstration")
    print(" ")
    print("-----------EXIT COMMANDS---------")
    print("exit- Close the assistant")
    print("quit - Close the assistant")
    print("bye - Close the assistant")
    print(" ")


# Retrieve and format the current system date.
def show_date():
    today = datetime.date.today()
    formatted_date = today.strftime(" %A, %d %B %Y")
    print(f"Today is {formatted_date}")


# Retrieve and display the current system time in 12-hour format.
def show_time():
    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime(" %I:%M %p ")
    print(f"The current time is {formatted_time}")


# Perform basic arithmetic and handle invalid numbers or division by zero.
def calculator():

    try:

        print("Mini Alexa Calculator")
        num1 = float(input("Enter the first number:"))
        num2 = float(input("Enter the second number:"))
        operator = input("Please select an operator (+,-,*,/)").strip()

        if operator == "+":
            add = num1 + num2
            print(add)
        elif operator == "-":
            sub = num1 - num2
            print(sub)
        elif operator == "*":
            Mul = num1 * num2
            print(Mul)
        elif operator == "/":
            div = num1 / num2
            print(div)
        else:
            print("Invalid Operator")

    except ValueError:
        print("Invalid input. Please enter numbers only")
    except ZeroDivisionError:
        print("Cannot divide by zero")


# Select a motivational quote randomly from a predefined list.
def show_quote():
    quotes = [
        "Action is eloquence.",
        "Doubt kills more dreams than failure ever will.",
        "Life isn't about finding yourself. Life is about creating yourself.",
        "Success is the sum of small efforts, repeated day-in and day-out.",
        "Failure is not the opposite of success; it is a stepping stone towards it.",
    ]
    selected_quote = random.choice(quotes)
    print(f"Here is your motivational quote: {selected_quote}")


# Select a random joke from the stored list.
def show_joke():
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything.",
        "How does the ocean say hi? It waves",
        "Why did the scarecrow win a Nobel Prize? Because he was outstanding in his field.",
        "What do you call a bear caught in the rain? A drizzly bear.",
        "Why did the banana go to the doctor? Because it wasn't peeling well.",
    ]
    selected_joke = random.choice(jokes)
    print(f"Here is a joke for you:\n{selected_joke}")


# Display a randomly selected fact.
def show_fact():
    facts = [
        "Natural honey never spoils.",
        "An ostrich's eye is larger than its brain.",
        "San Marino, founded in 301 AD, is the world's oldest surviving republic.",
        "A group of 23 people gives a 50.7%' chance that two share a birthday.",
        "Octopuses have three hearts and blue blood.",
    ]
    selected_fact = random.choice(facts)
    print(f"Here is an Interesting Fact for you:\n {selected_fact}")


# Generate a secret number and give higher/lower hints within a limited number of guesses.
def guessing_game():
    print("Number Guessing Game")
    secret_number = random.randint(1, 100)
    attempts = 0
    # Allow seven valid guesses to keep the game challenging.
    max_attempts = 7
    while attempts < max_attempts:
        try:
            guess = int(input("Guess a number between 1 to 100: \n"))
        except ValueError:
            print("Please enter a valid integer value")
            continue
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 to 100.")
            continue

        # Count only valid guesses; invalid inputs do not use an attempt.
        attempts += 1
        remaining_attempts = max_attempts - attempts
        print(f"Remaining attempts: {remaining_attempts}")
        if guess == secret_number:
            print("Congratulations! correct guess")
            print(f"You won in {attempts} attempts.")
            break
        elif guess < secret_number:
            print("Too low! Guess higher")
        else:
            print("Too high! Guess lower")

    if guess != secret_number:

        print("Game over! You have lost.")

    print(f"The actual secret number is {secret_number}")


# Rule-based AI: select an activity using fixed time conditions, not learned rules.
def recommendation_activity():
    print("AI Activity Recommendation")
    current_datetime = datetime.datetime.today()
    current_hour = current_datetime.hour
    print(f"The current hour is:  {current_hour}")
    if current_hour < 5:
        print("Get some rest")
    elif current_hour < 12:
        print("Start your day with exercise and breakfast")
    elif current_hour < 17:
        print("Focus on your work or studies")
    elif current_hour < 21:
        print("Relax or enjoy a walk")
    else:
        print("Prepare for sleep")


# Convert the final score into a binary output: 1 if positive, otherwise 0.
def step_activation(z):
    if z > 0:
        return 1
    else:
        return 0


# Demonstrate forward propagation through a single artificial neuron.
def perceptron(inputs, weights, bias):

    weighted_input1 = inputs[0] * weights[0]
    weighted_input2 = inputs[1] * weights[1]
    weighted_input3 = inputs[2] * weights[2]

    # Combine weighted inputs, add the bias, and apply the activation function.
    weighted_sum = weighted_input1 + weighted_input2 + weighted_input3
    final_score = weighted_sum + bias
    prediction = step_activation(final_score)

    print("\n----- Perceptron Calculation Details -----\n")

    print(f"Study: {inputs[0]} x {weights[0]} = {weighted_input1:.2f}")
    print(f"Attendance: {inputs[1]} x {weights[1]} = {weighted_input2:.2f}")
    print(f"Assignment: {inputs[2]} x {weights[2]} = {weighted_input3:.2f}")

    print(f"\nThe weighted sum is: {weighted_sum:.2f}")
    print(f"The bias is: {bias:.2f}")
    print(f"The final score is: {final_score:.2f}")
    print(f"The activation output is: {prediction}")

    return prediction


# Accept only numerical scores within the range of 0 to 10.
def get_valid_score(prompt):
    while True:
        try:
            score = float(input(prompt))
            if score >= 0 and score <= 10:
                return score
            else:
                print(
                    "Invalid score message. Please enter a score message between 1 to 10."
                )
        except ValueError:
            print("Invalid input. Please enter a valid number")


# Demonstrate binary classification with fixed parameters, without model training.
def perceptron_demo():
    print("AI Perceptron Demonstration")
    print("Enter scores between 0 to 10")
    study_score = get_valid_score("Enter your study score: ")
    attendance_score = get_valid_score("Enter your attendance score: ")
    assignment_score = get_valid_score("Enter your assignment score: ")
    inputs = [study_score, attendance_score, assignment_score]
    # Give study, attendance and assignment relative weights of 50%, 30% and 20%.
    weights = [0.5, 0.3, 0.2]
    # Require a weighted score above 6 to produce a positive classification.
    bias = -6
    prediction = perceptron(inputs, weights, bias)
    if prediction == 1:
        print("Pass")
    else:
        print("Fail")
    print(
        "This is an educational AI demonstration using manually assigned weights and bias."
    )


# Main command loop: normalize input and match keywords to the appropriate feature.
# Unrecognized commands return a fallback response; exit commands end the session.
while True:

    command = input("Enter your command:").strip().lower()
    if command == "help":
        show_help()

    elif command == "exit" or command == "quit" or command == "bye":
        print(f"Goodbye! {user_name}")
        break

    elif command == "hello":
        print(f"Hello {user_name}, nice to meet you!")

    elif command == "date":
        show_date()

    elif command == "time":
        show_time()

    elif command == "calculator":
        calculator()

    elif command == "fact":
        show_fact()

    elif command == "joke":
        show_joke()

    elif command == "quote":
        show_quote()

    elif command == "game":
        guessing_game()

    elif command == "recommend":
        recommendation_activity()

    elif command == "perceptron":
        perceptron_demo()

    elif command == "":
        print("Please enter a valid command")
    else:
        print("Unknown Command")
