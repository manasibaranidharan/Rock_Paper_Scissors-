# Rock_Paper_Scissors!
A simple Python Rock-Paper-Scissors game where the user plays against the computer. The game uses random choice generation, conditional logic, and user input handling to determine the winner and display the results interactively in the terminal.

# Rock, Paper, Scissors — Code Logic Explanation
This project is a simple terminal-based Rock-Paper-Scissors game built using Python. The player competes against the computer, and the winner is decided based on the classic game rules.

---

## 1. Importing the Random Module

```python id="h1k2m3"
import random
```

The `random` module is used to let the computer make a random choice between:

* Rock
* Paper
* Scissors

---

## 2. ASCII Art for Game Choices

```python id="a2b3c4"
Rock = '''
...
'''
```

Three multiline string variables are created:

* `Rock`
* `Paper`
* `Scissors`

These contain ASCII art representations of each choice, making the game more interactive and visually appealing.

---

## 3. Storing Choices in a List

```python id="d5e6f7"
game_images = [Rock, Paper, Scissors]
```

A list is used to store all three game images.

### Index Mapping

| Index | Choice   |
| ----- | -------- |
| 0     | Rock     |
| 1     | Paper    |
| 2     | Scissors |

This allows the program to access the correct image easily using the player's or computer's choice.

Example:

```python id="g8h9i0"
game_images[0]
```

returns the Rock ASCII art.

---

## 4. Displaying the Welcome Message

```python id="j1k2l3"
print("Welcome to the Rock, Paper and Scissors Game!")
```

This simply displays the title and introduction of the game to the user.

---

## 5. Taking User Input

```python id="m4n5o6"
user_choice = int(input("Choose 0 for Rock, 1 for Paper and 2 for Scissors\n"))
```

The user enters:

* `0` for Rock
* `1` for Paper
* `2` for Scissors

The input is converted to an integer using `int()`.

---

## 6. Validating User Input

```python id="p7q8r9"
if user_choice >= 0 and user_choice <= 2:
```

This checks whether the entered number is valid.

If valid:

* The program displays the user's selected ASCII art.

Example:

```python id="s1t2u3"
print(game_images[user_choice])
```

If the user enters an invalid number:

* The game later displays an error message.

---

## 7. Generating the Computer's Choice

```python id="v4w5x6"
computer_choice = random.randint(0, 2)
```

`random.randint(0, 2)` randomly generates:

* `0`
* `1`
* `2`

This represents the computer's move.

The selected ASCII art is then displayed.

---

## 8. Handling Invalid Inputs

```python id="y7z8a9"
if user_choice >= 3 or user_choice < 0:
```

If the user enters:

* a number greater than `2`
* or a negative number

the program prints:

```python id="b1c2d3"
"You have typed an invalid number, you lose!"
```

This prevents invalid indexing in the list.

---

## 9. Game Winning Logic

The program uses conditional statements (`if`, `elif`) to determine the winner.

---

### Special Cases

#### Case 1: User Wins

```python id="e4f5g6"
elif computer_choice == 2 and user_choice == 0:
```

* Computer → Scissors
* User → Rock

Rock beats Scissors, so the user wins.

---

#### Case 2: User Loses

```python id="h7i8j9"
elif computer_choice == 0 and user_choice == 2:
```

* Computer → Rock
* User → Scissors

Rock beats Scissors, so the user loses.

---

## 10. General Comparison Logic

```python id="k1l2m3"
elif computer_choice > user_choice:
```

If the computer’s number is larger than the user’s number:

* user loses

```python id="n4o5p6"
elif computer_choice < user_choice:
```

If the user’s number is larger:

* user wins

This works because of the numeric mapping:

* Rock → 0
* Paper → 1
* Scissors → 2

---

## 11. Draw Condition

```python id="q7r8s9"
elif computer_choice == user_choice:
```

If both choose the same option:

* the match is declared a draw.

---

# Overall Workflow

1. Display welcome message
2. Ask user for input
3. Validate the input
4. Display user's choice
5. Generate computer's random choice
6. Display computer's choice
7. Compare both choices
8. Print the final result

---

# Concepts Used

This project demonstrates:

* User input handling
* Lists
* Conditional statements
* Random number generation
* ASCII art
* Basic game logic
* Indexing
* Python control flow

