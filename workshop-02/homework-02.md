# Python 128 — Homework 2

This homework has three parts: a short recap of Workshop 2, exercises you write yourself, and a check of your code by the agent. Write your code in VS Code and run it from the terminal with `python homework2.py` (on some computers it's `python3`).

**Parts 1 and 2: keep the agent closed.** You write this code yourself. The agent comes in Part 3.

## Part 1: Recap

**Values** come in types. For now we use four:

| Type | What it is | Examples |
| --- | --- | --- |
| `int` | a whole number | `7`, `-3` |
| `float` | a number with a decimal point | `2.5` |
| `str` | text, always in quotes | `"hello"`, `"7"` |
| `bool` | yes or no | `True`, `False` |

**Variables** are names for values. `=` puts the value on the right into the name on the left. You can change a variable later, and it can use its own old value:

```python
coins = 10
coins = coins + 5   # coins is now 15
```

Names are in snake_case (`ticket_price`), can't start with a number, and `Price` and `price` are two different names.

**Comparisons** ask a question and give `True` or `False`:

| Code | Question |
| --- | --- |
| `a == b` | is a equal to b? |
| `a != b` | is a different from b? |
| `a < b`, `a > b` | is a less than b? more than b? |
| `a <= b`, `a >= b` | less or equal? more or equal? |

Remember: `=` puts a value in a variable, `==` asks whether two values are equal.

**Decisions.** Python checks each condition from top to bottom and runs only the first part whose answer is `True`. If none is, it runs `else`. The lines that belong to a part are pushed right with 4 spaces.

```python
temperature = 12

if temperature < 0:
    print("Freezing! Wear a coat.")
elif temperature < 15:
    print("Take a jacket.")
else:
    print("T-shirt weather.")
```

This prints `Take a jacket.`

**Asking the user.** `input()` always gives you text. Use `int()` to turn it into a whole number, or `float()` for a number with a decimal point:

```python
age = int(input("How old are you? "))
```

## Part 2: Exercises

Put all of these in one file called `homework2.py`. Start each exercise with a comment that says which exercise it is, like `# Exercise 3`.

1. **About you:** make four variables about yourself: your name (`str`), your age (`int`), your height in metres (`float`) and whether you have coded before (`bool`). Print each one, and print its type with `type()`.
2. **Your wallet:** you have 50 lari. Make a variable `wallet = 50`. A coffee costs 6 lari and a sandwich 9 lari. Take both out of `wallet` (change the variable, don't make a new one) and print what's left. Then print how many more coffees you could buy with what's left, using `//`, and how much money would be left after that, using `%`.
3. **True or False:** before you run them, write your guess for each of these in a comment. Then print them and compare.
   - `10 > 3`
   - `10 == 10.0`
   - `"10" == 10`
   - `7 != 7`
   - `3 >= 3`
   - `5 % 2 == 1`
4. **Even or odd:** ask the user for a whole number and print whether it is even or odd. Hint: a number is even when it divides by 2 with remainder 0.
5. **Grade:** ask the user for a score from 0 to 100 and print the grade:

   | Score | Grade |
   | --- | --- |
   | 91 to 100 | A |
   | 81 to 90 | B |
   | 71 to 80 | C |
   | 61 to 70 | D |
   | 51 to 60 | E |
   | 50 or less | F |

   Test it with 100, 91, 90, 75, 51, 50 and 0. Do all seven get the right grade?
6. **Taxi fare:** a ride costs 3 lari for the first 2 km. Every km after that costs 1.5 lari more. Ask the user how many km the ride is (a whole number) and print the fare. A 10 km ride should cost 15.0 lari, and a 1 km ride 3 lari.

**Bonus:** ask for the temperature and whether it is raining (`yes` or `no`). Print what to wear. Use at least one `elif`.

## Part 3: Check your work with the agent

Now open the agent in your homework folder with `cmd`. It does not write code here. It explains and checks yours.

Windows users: wherever this says `cmd`, type `cmdc`.

1. **Ask for an explanation.** Ask the agent to explain your grade program (exercise 5) line by line, as if you had never programmed. Is there anything in its explanation you didn't know?
2. **Ask it to check.** Ask the agent whether any score from 0 to 100 gets the wrong grade in your program, and tell it not to change the file.
3. **Fix it yourself.** If it found a problem, fix it by hand and test again. If you think the agent is wrong, check by running your program with that score.
4. **Write it down.** At the bottom of `homework2.py`, add a comment with two short answers: what the agent found, and whether it was right.

## How to submit

Upload `homework2.py` to the same GitHub repository you made for Homework 1, then send the link in Slack. If something doesn't work, send it anyway and write what went wrong in a comment. Mistakes are part of learning, and we'll go through them together in class.
