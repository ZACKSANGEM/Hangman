Python Hangman Game

This is a complete command-line version of the classic Hangman game, implemented in Python. The game involves guessing letters in a randomly selected word before the hangman figure is completed.

Project Description

The program selects a word at random from a predefined list. The user guesses letters one at a time. The game tracks the user's correct guesses, displays the hidden word's progress, and counts down the number of lives remaining. It utilizes loops and conditional checks to manage the game state until the word is guessed or the user runs out of lives.

How to Run

Make sure you have Python 3 installed on your system.

Clone this repository to your local machine.

Navigate to the project directory in your terminal or command prompt.

Run the Python script:

python hangman_game.py


Key Learnings

Game Loop Implementation: I learned how to structure a full game loop using a while statement that continues as long as the game is running.

Tracking State (Lives & Guesses): The project required maintaining and updating variables for the number of lives and the list of guessed letters.

List Manipulation: Extensive practice with lists to manage the word to be guessed, the guessed letters, and the visual display of the word.

External Assets: This day often involves using external assets (like ASCII art stages), demonstrating file organization and integration.

Technologies Used

Python 3.x

Command Line Interface (CLI)

Random Module for word selection

Disclaimer

This project was completed as part of Dr. Angela Yu's "100 Days of Code: The Complete Python Pro Bootcamp" on Udemy (Day 7). It is intended for educational purposes and as a demonstration of a foundational, multi-step programming project.
