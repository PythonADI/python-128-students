# Python 128 — Homework 3

This homework has three parts: a short recap of Workshop 3, exercises you write yourself, and a check of your code by the agent. Write your code in VS Code and run it from the terminal with `python homework3.py` (on some computers it's `python3`).

**Parts 1 and 2: keep the agent closed.** You write this code yourself. The agent comes in Part 3.

## Part 1: Recap

**Lists** keep many values under one name, in order:

```python
cities = ["Tbilisi", "Batumi", "Kutaisi"]
```

Counting starts at 0, so the first item is `cities[0]`. This list has 3 items, so the last one is `cities[2]`. You can also write `cities[-1]` for the last item.

| Code | What it does |
| --- | --- |
| `len(cities)` | how many items there are |
| `cities.append("Gori")` | add an item to the end |
| `cities.remove("Batumi")` | take an item out |
| `cities[0] = "Mtskheta"` | change the first item |
| `"Gori" in cities` | is it in the list? `True` or `False` |

**for** runs its block once for every item:

```python
for city in cities:
    print("Hello from", city)
```

**Adding up** needs a variable that starts at 0 *before* the loop:

```python
total = 0
for number in [4, 6, 10]:
    total = total + number
print(total)   # 20
```

**while** runs its block again and again, as long as its condition is `True`. Something in the block has to change, or it never stops. If that happens, press Ctrl+C.

```python
count = 3
while count > 0:
    print(count)
    count = count - 1
```

**break** leaves the loop right away:

```python
while True:
    answer = input("Type stop to finish: ")
    if answer == "stop":
        break
```

Use `for` when you already have the items. Use `while` when you don't know how many times it will take.

## Part 2: Exercises

Put all of these in one file called `homework3.py`. Start each exercise with a comment that says which exercise it is, like `# Exercise 3`.

1. **Favourite films:** make a list called `films` with three films you like. Print the first one, the last one and how many there are. Then add one film, remove one, and print the list again.
2. **Guess first:** before you run it, write in a comment what you think this prints. Then run it and compare.

   ```python
   numbers = [10, 20, 30]
   numbers.append(40)
   numbers[0] = 5
   print(numbers)
   print(len(numbers))
   print(numbers[-1])
   print(10 in numbers)
   ```

3. **Invitations:** make a list of four names. With a `for` loop, print `Dear ..., come to my party!` for each one. After the loop, print once how many people you invited.
4. **Temperatures:** here is a week in January: `temperatures = [4, -2, 0, 7, -5, 3, 7]`. With one `for` loop, count how many days were below 0, and add up all the temperatures. Then print the number of cold days and the average temperature (the total divided by how many days there are). You should get 2 cold days and an average of 2.0.
5. **Countdown:** ask the user for a whole number. Count down from it to 1 with a `while` loop, then print `Go!`. Test it with 5, with 1 and with 0. What should happen with 0?
6. **Cash register:** ask for prices one by one, as whole numbers, until the user types `0`. Then print how many prices there were and the total. If the total is 50 lari or more, take 10% off and print the new total too. The `0` doesn't count as a price. Test it with these:

   | Prices typed | Count | Total | After 10% off |
   | --- | --- | --- | --- |
   | 20, 30, 0 | 2 | 50 | 45.0 |
   | 5, 7, 0 | 2 | 12 | no discount |
   | 0 | 0 | 0 | no discount |

**Bonus:** write the guessing game yourself, without the agent, in a separate file called `my_guessing_game.py`. Put `secret = 7` at the top. Keep asking for a number, say `Too low` or `Too high`, and stop with `Correct!` when it is right. At the end, print how many tries it took.

## Part 3: Check your work with the agent

Now open the agent in your homework folder with `cmd`. It does not write code here. It explains and checks yours.

Windows users: wherever this says `cmd`, type `cmdc`.

1. **Ask for an explanation.** Ask the agent to explain your cash register (exercise 6) line by line, as if you had never programmed. Is there anything in its explanation you didn't know?
2. **Ask it to check.** Ask the agent whether any list of prices gives a wrong count or a wrong total in your program, and tell it not to change the file.
3. **Fix it yourself.** If it found a problem, fix it by hand and test again. If you think the agent is wrong, check by running your program with those prices.
4. **Write it down.** At the bottom of `homework3.py`, add a comment with two short answers: what the agent found, and whether it was right.

## How to submit

Upload `homework3.py` to the same GitHub repository as your other homework, then send the link in Slack. If you did the bonus, upload `my_guessing_game.py` too. If something doesn't work, send it anyway and write what went wrong in a comment. Mistakes are part of learning, and we'll go through them together in class.
