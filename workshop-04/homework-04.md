# Python 128 — Homework 4

This homework has three parts: a short recap of Workshop 4, exercises you write yourself, and a check of your code by the agent. Write your code in VS Code and run it from the terminal with `python homework4.py` (on some computers it's `python3`).

**Parts 1 and 2: keep the agent closed.** You write this code yourself. The agent comes in Part 3.

## Part 1: Recap

**A slice** takes a piece of a list. It starts at the first number and stops *before* the second one:

```python
cities = ["Tbilisi", "Batumi", "Kutaisi", "Gori", "Telavi"]
print(cities[1:3])  # ['Batumi', 'Kutaisi']
```

| Code | What you get |
| --- | --- |
| `cities[:2]` | the first two |
| `cities[2:]` | everything from index 2 to the end |
| `cities[-2:]` | the last two |
| `cities[::2]` | every second one |
| `cities[::-1]` | all of them, backwards |

A slice gives you a **new** list. `cities` itself does not change.

**A dictionary** keeps pairs. You look up a **key** and get its **value**:

```python
ages = {"Nino": 25, "Gio": 31}
print(ages["Gio"])  # 31
```

| Code | What it does |
| --- | --- |
| `ages["Ana"] = 19` | add Ana, or change her age if she is already there |
| `ages.pop("Gio")` | take Gio out |
| `"Nino" in ages` | is it one of the keys? `True` or `False` |
| `ages.get("Saba", 0)` | look up Saba, and get 0 if there is no Saba |
| `len(ages)` | how many keys there are |

Asking for a key that isn't there stops your program with a `KeyError`. So ask first:

```python
if "Saba" in ages:
    print(ages["Saba"])
else:
    print("I don't know Saba")
```

**A loop over a dictionary** gives you the keys, one at a time:

```python
for name in ages:
    print(name, "is", ages[name])
```

Use a list when the order matters. Use a dictionary when you want to find something by its name.

## Part 2: Exercises

Put all of these in one file called `homework4.py`. Start each exercise with a comment that says which exercise it is, like `# Exercise 3`. Print a label with every answer.

1. **Guess first:** before you run it, write in a comment what you think this prints. Then run it and compare.

   ```python
   days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
   print(days[:5])
   print(days[5:])
   print(days[1:3])
   print(days[::3])
   print(len(days[2:6]))
   print(days[-1])
   print(days[-1:])
   ```

   Then answer in a comment: the last two look almost the same. What is the difference?

2. **Two weeks of weather:** here are 14 days: `temperatures = [4, -2, 0, 7, -5, 3, 7, 1, 3, -1, 6, 8, 2, 9]`. With slices, make a list `week1` with the first seven days and a list `week2` with the other seven. Print the average of each week (use a loop to add up, like in Homework 3). You should get 2.0 and 4.0. Then let your program say which week was warmer.

3. **A film:** make a dictionary called `film` with three keys: `"title"`, `"year"` and `"minutes"`. Then do these one after another, and print `film` after each one:
   - print only the title
   - change the year to a different one
   - add a new key, `"rating"`, with a number from 1 to 10
   - take out `"minutes"`

   At the end, print `film.get("director", "unknown")`. What does it show, and why is there no error? Answer in a comment.

4. **Price list:** start with `prices = {"bread": 2, "milk": 5, "cheese": 18, "eggs": 8, "honey": 25}`. With one `for` loop, print every product with its price, count how many cost 10 lari or more, and add up all the prices. You should get 2 products and a total of 58. Now add the line `prices["honey"] = 9` before the loop and run it again. You should get 1 and 42.

5. **Votes:** a group of friends voted for dinner. Count the votes with a dictionary that starts empty, `counts = {}`.

   ```python
   votes = ["khinkali", "pizza", "khinkali", "sushi", "pizza", "khinkali"]
   ```

   | `votes` | `counts` at the end |
   | --- | --- |
   | the list above | `{'khinkali': 3, 'pizza': 2, 'sushi': 1}` |
   | `["pizza"]` | `{'pizza': 1}` |
   | `[]` | `{}` |

   Stuck? Do it on paper first, one vote at a time. What do you do when you see a food for the first time? And when it is already there?

6. **Who lives where:** write a small program that remembers people and their cities in a dictionary called `users`. It asks for a command again and again:

   | Command | What it does |
   | --- | --- |
   | `add` | asks for a name and a city, and saves them |
   | `find` | asks for a name and prints the city, or `I don't know this person` |
   | `remove` | asks for a name and takes it out, or prints `I don't know this person` |
   | `show` | prints everyone with their city, and how many people there are |
   | `stop` | prints `Bye!` and ends the program |

   For anything else, print `I don't know this command`. Test it with these, in this order, in one run:

   | You type | What you should see |
   | --- | --- |
   | `show` | 0 people |
   | `add`, Nino, Batumi | |
   | `add`, Gio, Gori | |
   | `find`, Nino | Batumi |
   | `find`, Saba | I don't know this person |
   | `add`, Nino, Telavi | |
   | `show` | Nino in Telavi, Gio in Gori, 2 people |
   | `remove`, Gio | |
   | `remove`, Gio | I don't know this person |
   | `dance` | I don't know this command |
   | `stop` | Bye! |

**Bonus:** in exercise 6, also keep a list called `history`. Add every command the user types to it. When the user types `stop`, print the last three commands with a slice. What happens if they typed only one command? Try it.

## Part 3: Check your work with the agent

Now open the agent in your homework folder with `cmd`. It does not write code here. It explains and checks yours.

Windows users: wherever this says `cmd`, type `cmdc`.

1. **Ask for an explanation.** Ask the agent to explain your program from exercise 6 line by line, as if you had never programmed. Is there anything in its explanation you didn't know?
2. **Ask it to check.** Ask the agent whether anything a user types can stop your program with an error or give a wrong answer, and tell it not to change the file.
3. **Fix it yourself.** If it found a problem, fix it by hand and test the whole table again. If you think the agent is wrong, check by running your program.
4. **Write it down.** At the bottom of `homework4.py`, add a comment with two short answers: what the agent found, and whether it was right.

## Before you send it

- You tried every row of every table.
- Your guesses are in comments, also the wrong ones.
- The two answers from Part 3 are at the bottom of the file.

## How to submit

Upload `homework4.py` to the same GitHub repository as your other homework, then send the link in Slack. If something doesn't work, send it anyway and write what went wrong in a comment. Mistakes are part of learning, and we'll go through them together in class.
