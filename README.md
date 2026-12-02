# Mini Alexa - Virtual AI Assistant

## Project Overview

Mini Alexa is a text-based virtual assistant developed in Python for the Nexbridge Technologies AI Internship Program (Project 1). It runs in the terminal and responds to predefined commands using rule-based logic. The project demonstrates Python fundamentals and basic AI, machine learning and deep learning concepts without using trained models or external APIs.

## Features

- Personalized greetings and session-based name storage
- Current system date and time
- Basic calculator with input validation and division-by-zero handling
- Random motivational quotes, jokes and facts
- Number guessing game with seven valid attempts
- Time-based activity recommendations
- Educational perceptron demonstration
- Help menu, unknown-command handling and graceful exit

## Technologies Used

- Python 3
- `datetime` — retrieves the current system date and time
- `random` — selects random content and generates the secret number for the game

Only Python standard library modules are used. No external packages or internet connection are required.

## Project Structure

```text
mini-alexa/
├── main.py
└── README.md
```

The application uses a single Python file with separate functions for each major feature.

## Installation and Usage

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the following command:

   ```bash
   python main.py
   ```

5. Enter your name and type `help` to view the available commands.

## Available Commands

| Command | Description |
| --- | --- |
| `hello` | Display a personalized greeting |
| `help` | List available commands |
| `date` | Display the current system date |
| `time` | Display the current system time |
| `calculator` | Perform addition, subtraction, multiplication or division |
| `quote` | Display a random motivational quote |
| `joke` | Display a random joke |
| `fact` | Display a random fact |
| `game` | Play the number guessing game |
| `recommend` | Recommend an activity based on the current hour |
| `perceptron` | Run the educational perceptron demonstration |
| `exit`, `quit`, `bye` | Close the assistant |

The calculator prompts for two numbers and an arithmetic operator. Commands are normalized by removing leading and trailing spaces and converting them to lowercase.

## AI, ML and DL Concepts

### Artificial Intelligence (AI)

The assistant uses predefined `if/elif` conditions to recognize commands and select responses. The activity recommendation feature uses the current system hour to choose a suitable activity. These features demonstrate rule-based decision-making rather than learned behavior.

### Machine Learning (ML) Concepts

Remembering the user's name during a session demonstrates basic state management. The activity recommendation feature illustrates simple classification and decision-tree logic. These are educational analogies only; the application does not learn from data or train a machine learning model.

### Deep Learning (DL) Concepts

The perceptron demonstration illustrates the calculation performed by a single artificial neuron. It accepts three scores between 0 and 10:

| Input | Weight |
| --- | ---: |
| Study | 0.5 |
| Attendance | 0.3 |
| Assignment | 0.2 |

A fixed bias of -6 is added to the weighted sum:

```text
z = (study × 0.5) + (attendance × 0.3) + (assignment × 0.2) - 6
```

The step activation function returns 1 (Pass) when `z > 0` and 0 (Fail) otherwise. The program displays the calculation details and classification. This illustrates forward propagation using manually assigned weights and bias, not a trained neural network or a reliable prediction of academic performance.

## Testing

Manual testing was performed during development, covering normal commands and invalid inputs. The following are representative test scenarios and expected results.

| Test scenario | Expected behavior |
| --- | --- |
| Startup and valid name | Personalized greeting and help hint |
| Empty name | Request a valid name |
| Date and time | Display current system values |
| Calculator: 12, 8, + | 20 |
| Calculator: 5, 0, / | Friendly division-by-zero error |
| Calculator: non-numeric input | Validation message |
| Repeated quote, joke and fact requests | Varying content from predefined lists |
| Game: invalid or out-of-range guess | Reject input without deducting an attempt |
| Game: seven incorrect valid guesses | Game over and reveal the secret number |
| Activity recommendation | Select an activity based on the current hour |
| Perceptron: 8, 7, 6 | Activation output 1 (Pass) |
| Perceptron: 2, 3, 4 | Activation output 0 (Fail) |
| Perceptron: 6, 6, 6 | Activation output 0 (Fail) |
| Perceptron: invalid score | Request a valid score |
| Unknown command | Friendly fallback response |
| Exit command | Goodbye message and program termination |

## Limitations

- The assistant recognizes predefined commands rather than unrestricted natural language.
- Session information is not saved after the program closes.
- Random content is selected from fixed lists and may repeat.
- The activity recommendation follows fixed time-based rules.
- The perceptron uses fixed weights and does not perform model training.
- The application is text-based and does not support voice input or a graphical interface.

## Learning Outcomes

This project provides practical experience with Python functions, variables, lists, loops, conditional statements, exception handling, standard library modules, session memory, rule-based AI and basic artificial neuron calculations. It also introduces software testing and project documentation.
