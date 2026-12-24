# Python 128 — Extra Homework 1: Workshops 1 and 2 again

[ქართული ვერსია](extra-homework-01-georgian.md)

This is extra practice on everything you have learned so far: `print()`, numbers, types, variables, comparisons, `if` / `elif` / `else` and `input()`. There is nothing new to learn first. It does not replace Homework 1 or Homework 2.

It has three parts: a recap, exercises in four levels from easy to harder, and a check with the agent. Do the levels in order. If you run out of time, send what you have.

**Parts 1 and 2: keep the agent closed.** You write this code yourself. The agent comes in Part 3.

## Set up your files

Make a folder called `extra-homework` and open it in VS Code. You will make these files in it:

| Level | What it practises | Files |
| --- | --- | --- |
| 1 | print and numbers | `level1.py` |
| 2 | types and variables | `level2.py`, `broken.py` |
| 3 | comparisons and decisions | `level3.py` |
| 4 | small programs that ask questions | `birthday.py`, `parking.py`, `delivery.py`, `calculator.py`, `quiz.py` |

Start each exercise with a comment that says which one it is, like `# Exercise 3`. Run a file from the terminal with `python level1.py` (on some computers it's `python3`).

---

## Part 1: Recap

Read this once, then come back to it whenever you get stuck.

**print.** Text goes in quotes. Math does not. A comma prints several things on one line and adds a space between them:

```python
print("3 + 4")          # 3 + 4
print(3 + 4)            # 7
print("3 + 4 =", 3 + 4) # 3 + 4 = 7
```

**Always print a label.** A bare `7` on the screen tells nobody anything. `Days left: 7` does.

**Math.**

| Operator | What it does | Example | Result |
| --- | --- | --- | --- |
| `+` `-` `*` | add, subtract, multiply | `9 * 2` | `18` |
| `/` | divide, always gives a decimal point | `9 / 2` | `4.5` |
| `//` | divide, keep only the whole part | `9 // 2` | `4` |
| `%` | what is left over after dividing | `9 % 2` | `1` |
| `**` | power | `9 ** 2` | `81` |

Python does `*`, `/`, `//` and `%` before `+` and `-`, like in school. Brackets go first.

**Types.** `int` is a whole number, `float` has a decimal point, `str` is text in quotes, `bool` is `True` or `False`. `type(x)` tells you which one `x` is. With `+`, numbers add and texts join, and mixing the two is an error:

```python
print(2 + 2)      # 4
print("2" + "2")  # 22
print(2 + "2")    # TypeError
```

**Variables.** `=` puts the value on the right into the name on the left. A variable can use its own old value:

```python
points = 10
points = points + 5
print("Points:", points)  # Points: 15
```

**Comparisons** ask a question and answer `True` or `False`: `==` equal, `!=` not equal, `<` less, `>` more, `<=` less or equal, `>=` more or equal. Remember: one `=` puts a value in, two `==` ask a question. Text must match exactly, so `"Yes" == "yes"` is `False`.

**Decisions.** Python goes from top to bottom and runs only the first part that is `True`:

```python
minutes_late = 12

if minutes_late <= 0:
    print("On time")
elif minutes_late <= 15:
    print("A little late")
else:
    print("Very late")
```

This prints `A little late`.

**input()** always gives you text. Turn it into a number when you want to do math with it:

| You want | Write |
| --- | --- |
| text | `city = input("Which city? ")` |
| a whole number | `age = int(input("How old are you? "))` |
| a number with a decimal point | `height = float(input("Your height? "))` |

**Test at the edges.** Mistakes hide where one answer changes to the next. If the rule is "18 or more", test 17, 18 and 19.

---

## Part 2: Exercises

### Level 1: print and numbers (`level1.py`)

**Exercise 1. Guess first.** Before you run it, write next to each line, in a comment, what you think it prints. Then run it. Put a `!` in the comment wherever you were wrong.

```python
print("10 + 5")
print(10 + 5)
print("10" + "5")
print("10 + 5 =", 10 + 5)
print("-" * 10)
print(20 - 4 * 3)
print((20 - 4) * 3)
print(17 // 5, 17 % 5)
```

**Exercise 2. The label lies.** Three of these lines say one thing and calculate another. Type them in, find the three, and fix the math. Do not change the text in the quotes.

```python
print("8 + 4 =", 8 * 4)
print("8 - 4 =", 8 - 4)
print("8 / 4 =", 8 // 4)
print("8 ** 2 =", 8 * 2)
```

When it is right, it prints:

```
8 + 4 = 12
8 - 4 = 4
8 / 4 = 2.0
8 ** 2 = 64
```

**Exercise 3. Time.** Let Python calculate each answer, and print it with a label that says what the number is (seconds, hours or minutes).

1. How many **seconds** are in one day? You should get `86400`.
2. How many **hours** are in a year of 365 days? You should get `8760`.
3. A film is 135 minutes long. How many full hours is that, and how many minutes are left over? Use `//` and `%`. You should get `2` hours and `15` minutes.

Then answer in a comment: the first answer needs `60` twice. Why?

### Level 2: types and variables (`level2.py`)

**Exercise 4. Which type?** For each value, first write your guess in a comment: `int`, `float`, `str` or `bool`. Then check with `print(type(...))`.

- `12`
- `"12"`
- `12.0`
- `False`
- `"False"`
- `12 / 4`
- `12 // 4`
- `"12" * 2`

You should find 2 `int`, 2 `float`, 3 `str` and 1 `bool`.

**Exercise 5. Savings.** Start with `savings = 120`. Change the same variable at every step (don't make new ones), and print it with a label after each step.

1. You get 45 lari as a present. Now you have `165`.
2. You buy a book for 30 lari. Now you have `135`.
3. You give half of it to your brother. Now you have `67.5`.

Then answer in a comment: which type was `savings` at the start, which type is it at the end, and what changed it?

**Exercise 6. Follow the values.** Do not run this yet. On paper, write down what `apples` and `pears` hold after every line. Then write in a comment what the three prints show, run it and compare.

```python
apples = 5
pears = apples
apples = apples + 3
print(apples, pears)
pears = pears * 2
print(apples, pears)
apples = pears
print(apples, pears)
```

If you got the first line wrong, read it again: does `pears` change when `apples` changes?

**Exercise 7. New floor.** A room is 5.5 metres long and 4 metres wide. Make variables `length`, `width` and `price_per_metre = 18` (lari for one square metre). Calculate and print, with labels:

1. the area of the floor (length times width): `22.0` square metres
2. the distance around the room (all four sides together): `19.0` metres
3. the price of the new floor: `396.0` lari

Now change only one line, `length = 6`. Run it again. You should get an area of `24`, a distance of `20` and a price of `432`. If you had to change more than one line, use your variables more.

**Exercise 8. Repair shop (`broken.py`).** This program has several mistakes. Make a separate file for it, because one broken line stops the whole file. Type it exactly like this and run it:

```python
Price = 15
2nd_price = 20
total = price + 2nd_price
print("Total:" + total)
```

Read the last line of the error, fix that one thing, and run it again. Repeat until it prints:

```
Total: 35
```

For each error you met, write a comment with its name (for example `NameError`) and what was wrong, in your own words.

### Level 3: comparisons and decisions (`level3.py`)

No `input()` in this level. Put the value in a variable at the top of each exercise, and change it to test.

**Exercise 9. True or False.** Set `x = 8`. Write your guess for each one in a comment, then print them.

- `x > 8`
- `x >= 8`
- `x != 8`
- `x % 4 == 0`
- `x / 2 == 4`
- `x == "8"`
- `"Tbilisi" == "tbilisi"`

You should get 3 `True` and 4 `False`.

**Exercise 10. Battery.** Make a variable `battery`. If it is less than 20, print `Charge your phone`. Otherwise print `You are fine`. At the end, always print the battery level with a label, like `Battery: 15`.

| battery | What it says |
| --- | --- |
| 5 | Charge your phone |
| 19 | Charge your phone |
| 20 | You are fine |
| 100 | You are fine |

**Exercise 11. Speed camera.** This program runs without an error, but it gives the wrong answer for 130. Type it in, find out why and fix it.

```python
speed = 130

if speed > 60:
    print("Too fast. Fine: 50 lari")
elif speed > 100:
    print("Much too fast. Fine: 150 lari")
else:
    print("Good speed")
```

After your fix:

| speed | What it says |
| --- | --- |
| 40 | Good speed |
| 60 | Good speed |
| 61 | Too fast. Fine: 50 lari |
| 100 | Too fast. Fine: 50 lari |
| 101 | Much too fast. Fine: 150 lari |
| 130 | Much too fast. Fine: 150 lari |

Then answer in a comment: in the first version, could any speed ever get the 150 lari fine? Why?

**Exercise 12. Two ifs, or if and elif?** These two programs look almost the same.

Program A:

```python
number = 12

if number % 2 == 0:
    print("It divides by 2")
if number % 3 == 0:
    print("It divides by 3")
```

Program B:

```python
number = 12

if number % 2 == 0:
    print("It divides by 2")
elif number % 3 == 0:
    print("It divides by 3")
```

1. Guess what each one prints for 12, for 9 and for 7. Write your guesses in a comment.
2. Run both with all three numbers. For which number do A and B print different things?
3. Finish this sentence in a comment: "I use a second `if` when ..., and I use `elif` when ..."

You need this for exercise 15.

### Level 4: small programs

Each program goes in its own file. The numbers in the tables are what the user types. Try **every** row before you say it is finished.

**Exercise 13. Birthday (`birthday.py`).** Ask for the user's name and the year they were born. Print how old they turn in 2030, in one sentence with their name in it.

| Name | Year | Your program prints something like |
| --- | --- | --- |
| Nino | 2005 | Nino turns 25 in 2030 |
| Giorgi | 1990 | Giorgi turns 40 in 2030 |

Then type a word where it asks for the year. What is the last line of the error? Copy it into a comment and explain it in your own words. You don't need to fix it: we learn how in a later workshop.

**Exercise 14. Parking (`parking.py`).** The first hour of parking is free. Every hour after that costs 2 lari. If you stay more than 10 hours, you pay 20 lari, no matter how long. Ask for the number of hours (a whole number) and print the price with a label.

| Hours | Price |
| --- | --- |
| 0 | 0 |
| 1 | 0 |
| 2 | 2 |
| 5 | 8 |
| 10 | 18 |
| 11 | 20 |
| 24 | 20 |

Stuck? Do it on paper first. For 5 hours, how many hours do you pay for? How did you get that number? Write that same step in Python.

**Exercise 15. Food delivery (`delivery.py`).** Ask for the price of the order (a whole number) and add the delivery:

| Order | Delivery |
| --- | --- |
| less than 30 lari | 7 lari |
| 30 to 59 lari | 4 lari |
| 60 lari or more | free |

Then ask `Do you have a promo code? (yes/no) `. If the answer is `yes`, take 5 lari off. Print the delivery price and the final price, both with labels.

| Order | Promo code | Delivery | Final price |
| --- | --- | --- | --- |
| 20 | no | 7 | 27 |
| 29 | yes | 7 | 31 |
| 30 | no | 4 | 34 |
| 59 | no | 4 | 63 |
| 60 | no | 0 | 60 |
| 100 | yes | 0 | 95 |

Hint: these are two separate questions, so think about exercise 12.

**Exercise 16. Calculator (`calculator.py`).** Ask for a first number, an operator and a second number. Numbers can have a decimal point, so use `float()`. The operator is text: `+`, `-`, `*` or `/`. Print the whole calculation with its result. For any other operator, print `I don't know this operator`.

| First | Operator | Second | Result |
| --- | --- | --- | --- |
| 8 | + | 2 | 10.0 |
| 8 | - | 2 | 6.0 |
| 8 | * | 2 | 16.0 |
| 8 | / | 2 | 4.0 |
| 2.5 | * | 4 | 10.0 |
| 8 | ? | 2 | I don't know this operator |

Then divide 8 by 0. What is the error called? Write it in a comment.

**Exercise 17. Quiz (`quiz.py`).** Write a quiz with three questions of your own. At least one answer is a number and at least one is a word.

1. Start with `score = 0`.
2. After each question, print `Correct!` and add 1 to `score`, or print the right answer.
3. At the end, print the score with a label, like `Your score: 2 out of 3`.
4. Then print one more line: `Perfect!` for 3, `Well done!` for 2, `Keep practising!` for 0 or 1.

Play it four times, so that you see a score of 0, 1, 2 and 3. Then ask a friend or someone at home to play it.

**Bonus. Change (`change.py`).** Ask for an amount in lari (a whole number) and print how many of each you need, starting with the biggest: 50, 20, 10 and 5 lari notes, then 2 and 1 lari coins. You only need `//`, `%` and one variable that gets smaller. No `if`.

| Amount | 50 | 20 | 10 | 5 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| 87 | 1 | 1 | 1 | 1 | 1 | 0 |
| 188 | 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 0 | 0 | 0 | 0 | 2 | 0 |

---

## Part 3: Check your work with the agent

Now open the agent in your `extra-homework` folder with `cmd`. It does not write code here. It asks, explains and checks.

Windows users: wherever this says `cmd`, type `cmdc`.

1. **Let it test you.** Type this:

   > I am a beginner. I have learned print, math operators, types, variables, comparisons, if/elif/else and input. Ask me 5 short questions about these, one at a time. Wait for my answer, then tell me if it is right. Do not use loops or lists.

2. **Ask it to check.** Ask the agent whether any order gets a wrong final price in your `delivery.py`, and tell it not to change the file.
3. **Try one more thing.** Run `delivery.py` and answer `Yes` with a capital Y. Do you get your 5 lari off? Ask the agent to explain why.
4. **Fix it yourself.** If you found a problem, fix it by hand and test all six rows again. If you think the agent is wrong, check by running your program.
5. **Write it down.** At the bottom of `delivery.py`, add a comment with two short answers: which of the agent's 5 questions was the hardest for you, and what the agent found in your program.

## Before you send it

- Every number on the screen has a label.
- Every label matches its math, and says the right unit.
- Your guesses are in comments, also the wrong ones.
- You answered the questions that ask for a comment (exercises 3, 5, 8, 11, 12, 13 and 16).
- You tried every row of every table.
- You can explain every line.

## How to submit

Upload the whole `extra-homework` folder to the same GitHub repository as your other homework (you can drag the folder into **Add file → Upload files**), then send the link in Slack. If something doesn't work, send it anyway and write what went wrong in a comment. Mistakes are part of learning, and we'll go through them together in class.
