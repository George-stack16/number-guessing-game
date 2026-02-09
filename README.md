# Number Guessing Game

A fun, beginner-friendly Python game where you try to guess a random number between 1 and 100.

## Features

✨ **Interactive Gameplay**
- Guess a random number between 1 and 100
- Get helpful hints (too high or too low)
- Play multiple rounds
- Track your best score

## Getting Started

### Prerequisites

- Python 3.6 or higher
- A terminal or command prompt
- Git (for cloning the repository)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/George-stack16/number-guessing-game.git
   cd number-guessing-game
   ```

2. **Run the game:**
   ```bash
   python src/game.py
   ```

## How to Play

1. Run the game using the command above
2. The computer thinks of a number between 1 and 100
3. Enter your guess
4. The game tells you if your guess is too high or too low
5. Keep guessing until you find the number
6. After winning, choose to play again or quit
7. See your game statistics at the end

## Example Session

```
==================================================
Welcome to the Number Guessing Game!
==================================================

I'm thinking of a number between 1 and 100.
Try to guess it in as few attempts as possible!

Enter your guess (1-100): 50
📈 Your guess is too low. Try again!

Enter your guess (1-100): 75
📉 Your guess is too high. Try again!

Enter your guess (1-100): 62
🎉 Congratulations! You guessed the number 62!
It took you 3 attempt(s).

Do you want to play again? (yes/no): no

==================================================
Game Statistics:
==================================================
Total games played: 1
Best score: 3 attempt(s)
Average attempts: 3.0
Thanks for playing! Goodbye!
```

## Project Structure

```
number-guessing-game/
├── src/
│   └── game.py          # Main game script
├── docs/                # Documentation folder
├── README.md            # This file
├── .gitignore           # Git ignore file
└── LICENSE              # License information
```

## Code Features

- **Input Validation:** Handles invalid inputs gracefully
- **User Feedback:** Clear messages and emojis for better UX
- **Game Statistics:** Tracks best score and average attempts
- **Replay Feature:** Play multiple rounds without restarting
- **Comments:** Well-documented code for learning

## Technologies Used

- **Language:** Python 3
- **Built-in Modules:** random, built-in functions
- **No External Dependencies:** Pure Python implementation

## Learning Outcomes

This project is perfect for beginners to learn:
- ✅ Basic Python syntax (variables, loops, conditionals)
- ✅ Functions and code organization
- ✅ Input/output operations
- ✅ Error handling with try/except
- ✅ Game logic and user experience design

## Author

**George-stack16**

## License

This project is open-source and available under the MIT License.

## Contributing

Found a bug or have a suggestion? Feel free to:
1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m "Add improvement"`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## Contact

- GitHub: [@George-stack16](https://github.com/George-stack16)
- Feel free to reach out with questions or feedback!

---

**Happy Gaming! 🎮**
