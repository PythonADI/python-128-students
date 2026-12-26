# Workshop 3 Lab: Lists and Loops

Work alone, on your own laptop. You will explain your program to a neighbour at the end.

**Goal:** keep many values in one list, and make Python repeat work for you with `for` and `while`. As last time, you write the code yourself, by hand. The agent helps you understand and check it.

**The one rule of this course:** you may use the agent for anything, but you must be able to explain every line you hand in.

Windows users: wherever this says `cmd`, type `cmdc`. Wherever it says `python3`, type `python`.

---

## Warm-up (agent closed, 10 minutes)

This is almost the ticket program from last time. **Do not run it.** Write down exactly what you think it prints.

```python
age = 30

if age < 6:
    print("free")
elif age < 18:
    print("5 lari")

print("Next, please!")
```

1. What does a 30-year-old see? Why is there no price?
2. Which part is missing? Add it, so that everyone from 18 up pays 10 lari.
3. Which line runs for every age? How do you know?

Then check your answers by running it.

---

## Core lab (60 minutes)

### Step 1. Your first list (agent closed)

Type `python3` with nothing after it to open interactive mode. Type these one at a time. Before each line, guess what it shows.

```python
groceries = ["bread", "milk", "eggs"]
groceries
len(groceries)
groceries[0]
groceries[2]
groceries[-1]
"milk" in groceries
"Milk" in groceries
groceries[3]
```

1. The list has 3 items. Why is the last one `groceries[2]` and not `groceries[3]`?
2. Read the last line of the error. What is it called, and what is it telling you?
3. Why is `"Milk" in groceries` False?

✅ Check: you can say which index the first item has, and which index the last one has.

Type `exit()` to leave interactive mode.

### Step 2. Change the list

Make a new folder for today:

```
mkdir shopping
cd shopping
```

Open the `shopping` folder in VS Code and create a file called `groceries.py`. Type this yourself:

```python
# My shopping list
groceries = ["bread", "milk", "eggs"]
print(groceries)

groceries.append("cheese")
print(groceries)

groceries.remove("milk")
print(groceries)

groceries[0] = "lavash"
print(groceries)
print("Items to buy:", len(groceries))
```

Before you run it, write down what each `print` shows. Then run it with `python3 groceries.py`.

Now try these, one at a time. Undo each change before the next.

1. Add two more things you want to buy. Where in the list do they go?
2. Add `groceries.remove("pizza")`. What happens? Read the last line of the error.
3. Ask first: write `if "pizza" in groceries:` and put the `remove` line under it, pushed right with 4 spaces. What happens now?

✅ Check: you can say what `append`, `remove` and `groceries[0] = ...` each do.

### Step 3. Once for every item: for

Create `receipt.py` and type:

```python
# Print every price
prices = [3, 5, 8]

for price in prices:
    print("Price:", price)

print("Thank you!")
```

Run it.

1. How many times did the line with `"Price:"` run? Who decided that?
2. Add a fourth price to the list and run it again. Did you have to change the loop?
3. Push `print("Thank you!")` right by 4 spaces and run it. What changed? Put it back.

✅ Check: you can say what is inside the variable `price` on the first turn, and on the last one.

### Step 4. Add it all up

**Write this yourself**, in `receipt.py`. Change it so that it also prints the total. Start from this:

```python
# Add up every price
prices = [3, 5, 8]
total = 0

for price in prices:
    print("Price:", price)
    # your line here: add price to total

print("Total:", total, "lari")
```

With `[3, 5, 8]` the total is 16 lari. Test it with these lists too:

| `prices` | Total |
|---|---|
| `[3, 5, 8]` | 16 |
| `[10]` | 10 |
| `[2.5, 2.5]` | 5.0 |
| `[]` (an empty list) | 0 |

1. Move `total = 0` inside the loop, so it is the first line there. What total do you get for `[3, 5, 8]`? Why? Move it back.
2. After the loop, add an `if`: when the total is 15 lari or more, print `Free delivery!`.

✅ Check: all four lists give the right total.

### Step 5. As long as it is true: while

Create `countdown.py` and type:

```python
# New Year countdown
count = 5

while count > 0:
    print(count)
    count = count - 1

print("Happy New Year!")
```

Run it.

1. Which question does Python ask before every turn?
2. Why does it print `1` but not `0`? Change one thing so that it prints `0` too.
3. Put a `#` in front of `count = count - 1` and run it. It never stops! Press **Ctrl+C** in the terminal. Why did it not stop by itself? Take the `#` away.

✅ Check: you have stopped an infinite loop with Ctrl+C.

### Step 6. Build the shopping list

Now put everything together. **Write this yourself**, in `shopping.py`. The program:

1. starts with an empty list: `groceries = []`
2. asks the user for one thing to buy, again and again
3. stops asking when the user types `done`
4. prints every item, one per line
5. prints how many items there are

It should look like this:

```
Add (or done): tea
Add (or done): honey
Add (or done): done
Buy tea
Buy honey
Items: 2
```

Start from this and fill in the rest:

```python
# Shopping list
groceries = []

while True:
    item = input("Add (or done): ")
    if item == "done":
        break
    # your line here: add item to the list

# your loop here: print every item

# your line here: print how many items there are
```

`while True` never stops by itself. `break` means: leave the loop now.

Test it three ways: add two items, add five items, and type `done` straight away.

✅ Check: `done` is not in your list, and all three tests work.

### Step 7. Check your work with the agent

Start the agent in your `shopping` folder with `cmd`, and choose **Yes, proceed**. It does not write code for you here. Ask:

> Explain shopping.py to me line by line. I am a beginner. Then check it: is there anything a user can type that gives a strange result? Do not change the file.

Read what it says. Try what it found: run the program and type exactly that. If you want to fix it, fix it **yourself**, by hand, and test again. If you think the agent is wrong, write down why.

✅ Check: you can explain why the loop stops, without the agent.

---

## Stretch tasks

Finished early? Pick any. The rule still applies: explain what you hand in.

- **No doubles:** if the item is already in the list, print `You already have that` and don't add it again. Hint: `in`.
- **Numbered list:** print `1. tea`, `2. honey` and so on. Hint: make a variable `number = 1` before the loop.
- **Most expensive:** go through `prices` with a `for` loop and find the biggest price, without using `max`. Hint: start with `biggest = prices[0]`.
- **The guessing game, by hand:** in Workshop 1 the agent wrote it. Now you know every part: a variable, `input`, `int`, `if`, `elif`, `else`, `while True` and `break`. Write your own with `secret = 7`.

---

## Explain-back (25 minutes)

Turn to the person next to you. Each of you has five minutes to:

1. Run `shopping.py` with things your partner chooses.
2. Point to the `while` loop and say what makes it stop.
3. Point to the `for` loop and say what is in the variable on each turn.
4. Explain why the first item in a list has index 0 and the last one doesn't have index `len(groceries)`.

The listener asks one "what does this line do?" question.

---

## Before next week

- Finish the core lab if you did not get through step 7.
- Keep your `shopping` folder.
- Do [Homework 3](homework-03.md).

## Quick reference

| I want to | Do this |
|---|---|
| Try one line of Python | `python3` with nothing after it, then `exit()` to leave |
| Run my program | `python3 shopping.py` |
| Stop my program when it is stuck | Press `Ctrl+C` |
| Start the agent | `cmd` in your project folder |
| Stop what the agent is doing | Press `Esc` |

| Python | What it does |
|---|---|
| `groceries = ["tea", "honey"]` | make a list with two items |
| `groceries = []` | make an empty list |
| `groceries[0]`, `groceries[-1]` | the first item, the last item |
| `groceries[0] = "milk"` | put a new value in the first place |
| `len(groceries)` | how many items there are |
| `groceries.append("milk")` | add an item to the end |
| `groceries.remove("tea")` | take out the first `"tea"` |
| `"tea" in groceries` | is it in the list? Gives True or False |
| `for item in groceries:` | run the block once for every item |
| `while count > 0:` | run the block again and again while this is True |
| `break` | leave the loop now |
