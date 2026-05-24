# Mini Quiz Game in Python

### Description

This is a simple command-line quiz game created in Python.  
The program asks the player multiple-choice or direct-answer questions and keeps track of the score. It is designed for beginners who want to practice Python basics such as:

- Variables
- If-Else Statements
- Input and Output
- Basic Program Flow
- String Comparison

---

### Features

- Interactive quiz gameplay
- Three quiz questions
- Instant answer feedback
- Beginner-friendly Python code
- Runs in the terminal or command prompt

---

### Technologies Used

- Python 3

---

### Requirements

Make sure Python 3 is installed on your computer.

Download Python here:

:contentReference[oaicite:0]{index=0}

---

### How to Run the Program

1. Save the code as:

```bash
quiz_game.py
```

2. Open the terminal or command prompt.

3. Navigate to the project folder.

4. Run the program using:

```bash
python quiz_game.py
```

or

```bash
python3 quiz_game.py
```

---

### Sample Output

```text
Welcome to the Quiz Game!
Do you want to play? yes

------------------------------

First question:

What is the capital of France? paris

Correct! You got the first question right!
```

---

### Code Overview

#### Starting the Game

```python
playing = input("Do you want to play? ")

if playing != "Yes" and playing != "yes":
    print("Okay, maybe next time!")
    quit()
```

This checks whether the player wants to continue the game.

---

#### Asking Questions

```python
answer_1 = input("What is the capital of France? ")
```

The program asks the player a question and stores the answer in a variable.

---

#### Checking Answers

```python
if answer_1 != "Paris" and answer_1 != "paris":
    print("Wrong answer!")
else:
    print("Correct!")
```

The program compares the player's answer with the correct answer and displays feedback.

---

### Project Structure

```text
mini-quiz-game/
│
├── quiz_game.py
└── README.md
```

---

### Questions Included

1. What is the capital of France?
2. What is the largest planet in our solar system?
3. Who wrote the play "Romeo and Juliet"?

---

### Learning Objectives

This project helps beginners learn:

- How to accept user input
- How conditional statements work
- How to create simple interactive programs
- Basic Python syntax and logic

---

### Possible Improvements

Future upgrades for the project may include:

- Adding a scoring system
- Using loops for replay functionality
- Making questions case-insensitive using `.lower()`
- Adding more questions
- Randomizing quiz questions
- Creating a graphical user interface (GUI)

---

### Author

Created by **Hazel Palang**

---

### License

This project is for educational purposes only.
