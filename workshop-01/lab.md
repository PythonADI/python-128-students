# Workshop 1 Lab: Your First Program with an Agent

Work alone, on your own laptop. You will explain your game to a neighbour at the end.

**Goal:** get the agent to build a number-guessing game, run it, understand it, and change it yourself.

**The one rule of this course:** you may use the agent for anything, but you must be able to explain every line you hand in.

Windows users: wherever this says `cmd`, type `cmdc`. Wherever it says `python3`, type `python`.

---

## Warm-up (agent closed, 10 minutes)

Read this program. **Do not run it.** Write down exactly what you think it prints.

```python
snacks = 3
print("I have", snacks, "snacks")

snacks = snacks + 2
print("Now I have", snacks)

if snacks > 4:
    print("Time to share")
else:
    print("Keeping them")
```

1. What are the three lines of output?
2. What would change if the first line were `snacks = 1`?

Never seen code before? Guess anyway. Guessing and then checking is how you learn to read it.

---

## Core lab (60 minutes)

### Step 1. Make a project folder and start the agent

```
mkdir guessing-game
cd guessing-game
cmd
```

Command Code asks whether you trust the files in this folder. Choose **Yes, proceed**. If it offers a demo, skip it for now.

### Step 2. Ask for the game

Type this prompt, or your own version of it:

> Create a file called guessing_game.py. It is a number-guessing game for the terminal. The computer picks a random whole number from 1 to 100. The player guesses. After each guess the program says "too low", "too high", or "correct". When the player is correct, show how many attempts it took. Keep the code simple and short: I am a beginner.

The agent will **ask permission** before it creates the file. Read what it is asking before you answer. Choose **allow once**.

✅ Check: a file named `guessing_game.py` now exists in your folder.

### Step 3. Run it yourself

Open a **second** terminal window, go to the same folder, and run the game:

```
cd guessing-game
python3 guessing_game.py
```

Play one full game.

✅ Check: you won, and it told you how many attempts you needed.

### Step 4. Understand it

Open `guessing_game.py` in VS Code. Then ask the agent:

> Explain guessing_game.py to me line by line. I have never programmed before.

Now, **without the agent**, answer in writing:

1. Which line picks the secret number?
2. Which line reads what the player types?
3. What makes the game stop?

You will be asked these in the explain-back.

### Step 5. Change a rule by hand

**Close the agent for this step.** In VS Code, change the game so the number is from 1 to 20 instead of 1 to 100. Save and run it again.

✅ Check: the game now tells you the range is 1 to 20, and the secret number never goes above 20. If the message still says 100, you have found something worth noticing: how many places did the range appear in the code?

### Step 6. Add a feature with the agent

Ask the agent:

> Change the game so the player has only 5 attempts. If they run out, show the secret number and end the game.

This time the agent shows you a **change to an existing file**. Before you allow it, find the lines it wants to add and the lines it wants to remove. Then allow it, run the game, and lose on purpose.

✅ Check: after 5 wrong guesses the game ends and reveals the number.

### Step 7. Break it

Run the game and type `banana` instead of a number.

1. What happened?
2. Read the last line of the error message. What is it telling you?
3. Now ask the agent to fix it. Paste the error and say what you typed.

✅ Check: typing `banana` now gives a friendly message and the game continues.

---

## Stretch tasks

Finished early? Pick any. The rule still applies: explain what you hand in.

- **Play again:** after a game ends, ask whether the player wants another round.
- **Difficulty levels:** easy (1 to 20, 8 attempts), medium (1 to 100, 7 attempts), hard (1 to 1000, 10 attempts).
- **Best score:** remember the fewest attempts between runs by saving it to a file.
- **Think about it:** what is the smallest number of attempts that always wins for 1 to 100? Ask the agent, then check its answer by playing.
- **Reverse it:** you think of a number and the computer guesses.

---

## Explain-back (25 minutes)

Turn to the person next to you. Each of you has five minutes to:

1. Show the game running.
2. Point to the line that picks the secret number, and the line that ends the game.
3. Show the change you made by hand in step 5.
4. Describe one moment where the agent did something you did not expect.

The listener asks one "what does this line do?" question.

---

## Before next week

- Finish the core lab if you did not get through step 7.
- Keep your `guessing-game` folder. We use it again.
- Write down one thing the agent did that confused you. Bring it.

## Quick reference

| I want to | Do this |
|---|---|
| Start the agent | `cmd` in your project folder |
| Stop what the agent is doing | Press `Esc` |
| See the agent's commands | Type `/help` |
| Start a fresh conversation | Type `/clear` |
| Run my program | `python3 guessing_game.py` in a second terminal |
| Stop my program when it is stuck | Press `Ctrl+C` |
