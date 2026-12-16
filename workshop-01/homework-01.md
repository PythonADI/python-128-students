# Python 128 — Homework 1

Welcome to your first Python homework! It has three parts: a short intro to print() and numbers, a few small exercises, and the guessing game we started in class. Write your code in VS Code, save each file with the .py ending, and run it from the terminal with `python file_name.py` (on some computers it's `python3`).

## Part 1: print() and numbers

print() shows something on the screen. Text goes inside quotes. Numbers and math don't need quotes.

```python
print("Hello, world!")
print(5)
print(2 + 3)
print("2 + 3")
```

This prints:

```
Hello, world!
5
5
2 + 3
```

Notice the last two lines. Without quotes, Python does the math. With quotes, it prints the text exactly as you wrote it.

Python knows these math operators:

| Operator | What it does | Example | Result |
| --- | --- | --- | --- |
| + | add | 7 + 2 | 9 |
| - | subtract | 7 - 2 | 5 |
| * | multiply | 7 * 2 | 14 |
| / | divide | 7 / 2 | 3.5 |
| // | divide, keep only the whole part | 7 // 2 | 3 |
| % | remainder after dividing | 7 % 2 | 1 |
| ** | power | 7 ** 2 | 49 |

You can print text and a number together by putting a comma between them. Python adds a space for you:

```python
print("7 + 2 =", 7 + 2)
```

This prints `7 + 2 = 9`.

## Part 2: Exercises

Put all of these in one file called `homework1.py`.

1. **Hello:** print `Hello, I am a student`.
2. **About you:** print three more lines about yourself, for example your name, why you want to learn Python, and something you like doing.
3. **Calculator:** pick two numbers and print the result of all seven operators from the table, with a label, like `print("15 + 4 =", 15 + 4)`.
4. **Everyday math:** print the answers to these:
   - How many minutes are in a week? (7 days, 24 hours, 60 minutes)
   - Four friends split a 90 lari bill. How much does each pay? Try it with /, then with // and %, and see what each one tells you.
   - What is 2 to the power of 10?
   - Is 17 even or odd? Hint: `17 % 2` gives 0 for even numbers and 1 for odd ones.
5. **Guess first:** before you run it, guess what `print(2 + 3 * 4)` and `print((2 + 3) * 4)` show. Then run them. Were you right?

## Part 3: Lab: finish the guessing game with the agent

In class you read a guessing-game program and worked out what it does. Now you will build your own with the agent, Command Code. You don't write any code yourself here: you describe what you want in plain words, then run it, test it and check what the agent made. Follow the steps of the [Workshop 1 lab](lab.md) that you didn't finish in class.

Windows users: wherever this says `cmd`, type `cmdc`. Wherever it says `python3`, type `python`.

1. **Start the agent.** Make a new folder called `guessing-game`, open it in the terminal and start the agent with `cmd`. When it asks whether you trust the folder, choose **Yes, proceed**.
2. **Describe the game in your own words.** Tell the agent you want a number-guessing game in a file called `guessing_game.py`: the computer picks a secret number from 1 to 100, the player guesses, the game says "too low", "too high" or "correct", and at the end it shows how many tries it took. Tell it you are a beginner and want the code short and simple. When it asks permission to create the file, read what it asks and choose **allow once**.
3. **Play it.** Open a second terminal in the same folder and run `python3 guessing_game.py`. Play one full game. Did it work the way you described?
4. **Understand it.** Ask the agent to explain the game to you line by line, as if you had never programmed. Then, without the agent, write down your answers: which part picks the secret number, which part reads what the player types, and what makes the game stop.
5. **Change the range.** Ask the agent to make the secret number go from 1 to 20 instead. Play again. Does the game's first message also say 20 now?
6. **Limit the tries.** Ask the agent to give the player only 5 tries, and to show the secret number if they run out. Before you allow the change, look at what the agent wants to add and remove. Then play and lose on purpose.
7. **Try to break it.** Run the game and type a word like `banana` instead of a number. What happens? Tell the agent what you typed, paste the error it showed and ask it to fix the game. Check that typing a word now gives a friendly message.
8. **Notice.** Write down one thing the agent did that surprised or confused you. Bring it to the next class.

Keep your `guessing-game` folder. We use it again.

## How to submit

Upload both files, `homework1.py` and `guessing_game.py`, to GitHub. If something doesn't work, send your code anyway and write what went wrong. Mistakes are part of learning, and we'll go through them together in class.
