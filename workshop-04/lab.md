# Workshop 4 Lab: Slices and Dictionaries

Work alone, on your own laptop. You will explain your program to a partner at the end.

**Goal:** take a piece of a list with a slice, and look things up by name in a dictionary. At the end you build a small café program that knows its prices. As last time, you write the code yourself, by hand. The agent helps you understand and check it.

**The one rule of this course:** you may use the agent for anything, but you must be able to explain every line you hand in.

Windows users: wherever this says `cmd`, type `cmdc`. Wherever it says `python3`, type `python`.

---

## Warm-up (agent closed, 10 minutes)

Everything here is from last time. **Do not run it.** Write down exactly what you think it prints.

```python
queue = ["Ana", "Gio", "Nino"]
queue.append("Dato")
queue.remove("Gio")

for name in queue:
    print("Next:", name)

print(queue[0], queue[-1])
print(len(queue))
```

1. How many times does it print `Next:`? Who decided that?
2. Nino had index 2 at the start. Which index does Nino have at the end? Why?
3. You want to print `That's all!` once, after the last name. Where does that line go, and how many spaces are in front of it?

Then check your answers by running it.

---

## Core lab (60 minutes)

### Step 1. Take a piece of a list (agent closed)

Type `python3` with nothing after it to open interactive mode. Type these one at a time. Before each line, guess what it shows.

```python
runners = ["Ana", "Gio", "Nino", "Dato", "Eka", "Saba"]
runners[0:3]
runners[1:3]
runners[:3]
runners[3:]
runners[-2:]
runners[::2]
runners[::-1]
runners
```

1. `runners[0:3]` starts at index 0. Which is the last index you get? Is `runners[3]` in there?
2. What does Python do when you leave out the number before the `:`? And after it?
3. Look at the last line. Did all that slicing change `runners`?

Now type `runners[4:100]`, and then `runners[100]`. One of them is an error and one is not. Which?

✅ Check: you can say why `runners[1:3]` gives two names and not three.

Type `exit()` to leave interactive mode.

### Step 2. Who gets a medal?

Make a new folder for today:

```
mkdir cafe
cd cafe
```

Open the `cafe` folder in VS Code and create a file called `race.py`. Type this yourself:

```python
# Race results, the fastest first
runners = ["Ana", "Gio", "Nino", "Dato", "Eka", "Saba"]

winners = runners[:3]
print("Winners:", winners)
```

Run it with `python3 race.py`. Now **write these yourself**, under it:

1. Make a variable `others` with everyone after the first three, and print it with a label.
2. Print the last two runners with a label. Count from the end.
3. With a `for` loop over `winners`, print `Medal for Ana`, `Medal for Gio` and `Medal for Nino`.

Then test it. Add `"Lika"` to the end of `runners` and run it again. Which lines changed? Now make the list only `["Ana", "Gio"]`. Is there an error?

✅ Check: your program works for 7 runners and for 2 runners, and you only changed the first list.

### Step 3. Your first dictionary (agent closed)

Open interactive mode again with `python3`. Guess before each line.

```python
menu = {"coffee": 6, "tea": 4, "cake": 9}
menu
len(menu)
menu["tea"]
"cake" in menu
9 in menu
menu["Tea"]
menu[0]
```

1. In `"tea": 4`, which part is the **key** and which part is the **value**?
2. Why is `9 in menu` False, when 9 is right there?
3. The last two lines give an error. What is it called, and what is it telling you?

✅ Check: you can say what goes inside the square brackets for a list, and what goes there for a dictionary.

Type `exit()` to leave interactive mode.

### Step 4. Change the menu

Create `menu.py` in your `cafe` folder and type:

```python
# The café menu
menu = {"coffee": 6, "tea": 4, "cake": 9}
print(menu)

menu["juice"] = 5
print(menu)

menu["tea"] = 3
print(menu)

menu.pop("cake")
print(menu)
print("Things on the menu:", len(menu))
```

Before you run it, write down what each `print` shows. Then run it.

Now try these, one at a time. Undo each change before the next.

1. `menu["juice"] = 5` and `menu["tea"] = 3` look the same. One adds something new, one changes something. How does Python know which to do?
2. Add `menu.pop("pizza")`. What happens? Fix it the way you did with lists last time: ask first with `if "pizza" in menu:`.
3. Add `print(menu.get("pizza"))` and `print(menu.get("pizza", 0))`. What does each one show? Is there an error?

✅ Check: you can add a price, change a price and take something off the menu.

### Step 5. Print the whole menu

Create `board.py` and type:

```python
# The board on the wall
menu = {"coffee": 6, "tea": 4, "cake": 9, "juice": 5}

for item in menu:
    print(item, "costs", menu[item], "lari")
```

Run it.

1. What is inside `item` on the first turn: the key or the value?
2. Where does the price come from?
3. **Write this yourself:** count how many things cost 5 lari or less, and print the number once, after the loop. Start with `cheap = 0` before the loop.

| `menu` | 5 lari or less |
|---|---|
| `{"coffee": 6, "tea": 4, "cake": 9, "juice": 5}` | 2 |
| `{"coffee": 6, "cake": 9}` | 0 |
| `{"water": 1}` | 1 |

✅ Check: all three menus give the right number.

### Step 6. Build the café

Now put everything together. **Write this yourself**, in `cafe.py`. The program:

1. has a menu with at least four things and their prices
2. asks the user what they want, again and again
3. stops asking when the user types `done`
4. if the thing is on the menu, says what it costs and adds the price to the total
5. if it is not on the menu, says so, and the total stays the same
6. prints the total at the end

It should look like this:

```
Order (or done): coffee
coffee costs 6 lari
Order (or done): pizza
Sorry, we don't have pizza
Order (or done): cake
cake costs 9 lari
Order (or done): done
Total: 15 lari
```

Start from this and fill in the rest:

```python
# A small café
menu = {"coffee": 6, "tea": 4, "cake": 9, "juice": 5}
total = 0

while True:
    item = input("Order (or done): ")
    if item == "done":
        break
    # your lines here: is item on the menu?
    # yes: print the price and add it to total
    # no: say sorry

# your line here: print the total
```

You know this loop: it is your shopping list from last time.

| You type | Total |
|---|---|
| coffee, cake, done | 15 |
| tea, tea, tea, done | 12 |
| pizza, tea, done | 4 |
| done | 0 |

✅ Check: all four rows give the right total, and `pizza` does not stop your program with an error.

### Step 7. Check your work with the agent

Start the agent in your `cafe` folder with `cmd`, and choose **Yes, proceed**. It does not write code for you here. Ask:

> Explain cafe.py to me line by line. I am a beginner. I know lists, for, while, if and dictionaries. Then check it: is there anything a user can type that gives a strange result? Do not change the file.

Read what it says. Try what it found: run the program and type exactly that. If you want to fix it, fix it **yourself**, by hand, and test all four rows again. If you think the agent is wrong, write down why.

✅ Check: you can explain what happens when the user types something that is not on the menu, without the agent.

---

## Stretch tasks

Finished early? Pick any. The rule still applies: explain what you hand in.

- **The receipt:** start with an empty list `order = []` and add every thing the user buys. At the end, print each one with its price, and then the last two things they ordered. Hint: a slice.
- **How many of each?** Use a second dictionary, `counts = {}`. After three teas and a cake it should be `{'tea': 3, 'cake': 1}`. Hint: if the item is already in `counts`, add 1 to it. If not, put 1.
- **Most expensive:** go through `menu` with a `for` loop and print the **name** of the most expensive thing. Hint: start with `best = "coffee"` and compare `menu[item]` with `menu[best]`.
- **Backwards:** a slice works on text too. Try `"Tbilisi"[:3]`. Then ask the user for a word, print it backwards, and say if it is the same both ways, like `level`.

---

## Explain-back (25 minutes)

Work with a partner. Each of you has five minutes to:

1. Share your screen and run `cafe.py` with things your partner chooses.
2. Point to the line that checks the menu, and say what would happen without it.
3. Point to `menu[item]` and say what is the key, and what comes back.
4. Show one slice in `race.py`, and explain which items it takes and which one it stops before.

The listener asks one "what does this line do?" question.

---

## Before next time

- Finish the core lab if you did not get through step 7.
- Keep your `cafe` folder.
- Do [Homework 4](homework-04.md).

## Quick reference

| I want to | Do this |
|---|---|
| Try one line of Python | `python3` with nothing after it, then `exit()` to leave |
| Run my program | `python3 cafe.py` |
| Stop my program when it is stuck | Press `Ctrl+C` |
| Start the agent | `cmd` in your project folder |
| Stop what the agent is doing | Press `Esc` |

| Slices | What you get |
|---|---|
| `runners[0:3]` | indexes 0, 1 and 2. It stops before 3 |
| `runners[:3]` | the first three |
| `runners[3:]` | everything from index 3 to the end |
| `runners[-2:]` | the last two |
| `runners[::2]` | every second item |
| `runners[::-1]` | the whole list backwards |

| Dictionaries | What it does |
|---|---|
| `menu = {"tea": 4, "cake": 9}` | make a dictionary with two keys |
| `menu = {}` | make an empty dictionary |
| `menu["tea"]` | look up the value for `"tea"` |
| `menu["juice"] = 5` | add a new key, or change it if it is already there |
| `menu.pop("cake")` | take out `"cake"` and its value |
| `"tea" in menu` | is it one of the keys? Gives True or False |
| `menu.get("pizza", 0)` | look it up, and get 0 if it isn't there |
| `len(menu)` | how many keys there are |
| `for item in menu:` | run the block once for every key |
