# Rock, Paper, Scissors in Python

A lightweight and straightforward console game of Rock, Paper, Scissors built with Python. Challenge the computer to see if you can win!

## How to Play
1. Run the script in your terminal.
2. The computer will randomly select Rock, Paper, or Scissors.
3. Type your choice (`rock`, `paper`, or `scissors`) when prompted and press Enter.
4. The game will evaluate your answer and declare a Win, Loss, or Draw.

## Requirements
* [Python 3.x](https://python.org) installed on your local machine.

## Quick Start
1. Clone this repository to your local machine:
   ```bash
   git clone https://github.com
   ```
2. Navigate to the project directory:
   ```bash
   cd py-rps-game
   ```
3. Run the script:
   ```bash
   python rps.py
   ```

## Code Example
Your game logic is driven by a simple randomized list lookup and conditional checks:
```python
randm = memorynum % len(data) 
correct = data[randm] 
print(correct) 

answer = input("What is your answer? ").lower() 

if correct == "rock" and answer == "paper": 
    print("You Win!") 
elif correct == "paper" and answer == "scissors": 
    print("You Win!") 
elif correct == "scissors" and answer == "rock": 
    print("You Win!") 
elif answer == correct: 
    print("Draw") 
else: 
    print("You Lose")
```

## Contributing
Contributions, enhancements, and suggestions are always welcome! Feel free to fork the repository and submit a pull request.
