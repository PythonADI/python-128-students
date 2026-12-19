# Workshop 2 Lab: Values, Variables and Decisions

Work alone, on your own laptop. You will explain your program to a neighbour at the end.

**Goal:** understand what values and variables are, use Python's math, and write a program that makes decisions with `if`, `elif` and `else`. Most of today you write the code yourself, by hand. The agent helps you understand and check it.

**The one rule of this course:** you may use the agent for anything, but you must be able to explain every line you hand in.

Windows users: wherever this says `cmd`, type `cmdc`. Wherever it says `python3`, type `python`.

---

## Warm-up (agent closed, 10 minutes)

Read this program. **Do not run it.** Write down exactly what you think it prints.

```python
# Buying cinema tickets
price = 12
quantity = 3
total = price * quantity
print("Total:", total)

price = 10
print("Total:", total)
print("New total:", price * quantity)
```

1. What are the three lines of output?
2. We changed `price` to 10. Why did the second line not change?
3. Which line does Python skip completely?

Then check your answers by running it.

---

## Core lab (60 minutes)

### Step 1. Values and their types (agent closed)

Open a terminal and type `python3` with nothing after it. You are now in Python's interactive mode: every line runs as soon as you press Enter. Before each line, guess what it shows.

```python
5
2.5
"hello"
True
type(5)
type(2.5)
type("5")
type(True)
5 + 5
"5" + "5"
"ha" * 3
7 / 2
7 // 2
7 % 2
2 ** 3
5 + "5"
```

1. `5` and `"5"` look almost the same. What is the difference?
2. `5 + "5"` gave an error. Read the last line of it. What is it called, and what is it telling you?
3. Which operator gives you the remainder? Where could that be useful?

These are the four kinds of value we use for now:

| Type | What it is | Examples |
|---|---|---|
| `int` | a whole number | `7`, `-3`, `2026` |
| `float` | a number with a decimal point | `2.5`, `0.1` |
| `str` | text, always in quotes | `"hello"`, `"5"` |
| `bool` | yes or no | `True`, `False` |

Type `exit()` to leave interactive mode.

### Step 2. Variables

A variable is a name for a value, so you can use it later. `=` means "put the value on the right into the name on the left".

```
mkdir cinema
cd cinema
```

Open the `cinema` folder in VS Code and create a file called `variables.py`. Type this yourself (do not copy and paste):

```python
# Facts about me
name = "Nino"
age = 19
height = 1.68
likes_python = True

print(name, "is", age, "years old")
print("Next year", name, "will be", age + 1)

# A birthday: the new age goes back into the same variable
age = age + 1
print("Now", name, "is", age)
```

Change the values to your own and run it with `python3 variables.py`.

Now try these, one at a time, and run the file after each. Undo each change before the next.

1. Add `print(Name)` with a capital N. What happens?
2. Add `2nd_place = "Ana"`. What happens?
3. Add `print(type(height))`. What does it show?

✅ Check: you can say why `name` works but `Name` does not, and why a variable name cannot start with a number.

**Naming rule for this course:** variable names are in snake_case: small letters, words joined with `_`, and they say what they hold. `ticket_price`, not `x` or `TicketPrice`.

### Step 3. Comparisons give True or False (agent closed)

Back in interactive mode (`python3`), guess first:

```python
age = 15
age > 12
age < 12
age == 15
age != 15
age >= 15
"Ana" == "ana"
```

1. `age = 15` showed nothing, but `age == 15` showed `True`. What is the difference between `=` and `==`?
2. Why is `"Ana" == "ana"` False?

✅ Check: you can read `age >= 12` out loud as a question.

### Step 4. Your first decision

Create `cinema.py` and type:

```python
# Can this person come to the film alone?
age = 10

if age >= 12:
    print("Enjoy the film!")
else:
    print("Please come with an adult.")

print("Thank you for visiting.")
```

Run it. Then change `age` to 12, then to 14, and run it each time.

1. Why are the two `print` lines under `if` and `else` pushed to the right?
2. Delete the spaces before `print("Enjoy the film!")` and run it. What happens? Put them back.
3. Why does `Thank you for visiting.` print every time?

✅ Check: the program gives the right answer for 10, 12 and 14.

### Step 5. More than two choices with elif

The cinema has these ticket prices:

| Age | Price |
|---|---|
| under 6 | free |
| 6 to 17 | 5 lari |
| 18 to 64 | 10 lari |
| 65 and over | 4 lari |

**Write this yourself**, in a new file `tickets.py`. Start from this and fill in the rest:

```python
# Ticket price by age
age = 30

if age < 6:
    print("Your ticket is free")
elif age < 18:
    print("Your ticket costs 5 lari")
```

Add one more `elif` and an `else`. Test it with these ages: 3, 6, 12, 17, 18, 30, 64, 65, 80.

1. Python checks the conditions from top to bottom and stops at the first one that is True. Why does `age < 18` not also catch a 3-year-old?
2. Move the `age < 18` check above `age < 6`. What price does a 3-year-old get now? Move it back.

✅ Check: all nine test ages get the right price.

### Step 6. Ask the user, and break it

Replace `age = 30` with:

```python
age_text = input("How old are you? ")
age = int(age_text)
```

`input()` always gives you text, even when someone types a number. `int()` turns the text into a whole number, so you can compare it with a number.

Run it and type a few ages. Then type `twelve`.

1. What happened? Read the last line of the error.
2. Change the second line to `age = age_text`, run it, and type `30`. What error do you get now? Why? Put `int` back.

You don't need to fix the `twelve` case yet. We learn how in a later workshop.

### Step 7. Check your work with the agent

Start the agent in your `cinema` folder with `cmd`, and choose **Yes, proceed**. This time it does not write code for you. Ask:

> Explain tickets.py to me line by line. I am a beginner. Then check it: is there any age that gets the wrong price? Do not change the file.

Read what it says. If it found a problem, fix it **yourself**, by hand, and test again. If you think the agent is wrong, write down why.

✅ Check: you can explain why each age gets its price, without the agent.

---

## Stretch tasks

Finished early? Pick any. The rule still applies: explain what you hand in.

- **Weekend price:** ask whether it is the weekend (`yes` or `no`). On the weekend, adult tickets cost 12 lari.
- **Even or odd:** ask for a number and say whether it is even or odd. Hint: `%`.
- **Leap year:** ask for a year. A year that divides by 400 is a leap year. Otherwise, a year that divides by 100 is not. Otherwise, a year that divides by 4 is. Every other year is not. You only need `if`, `elif` and `else`.
- **Think about it:** what does `0.1 + 0.2` print? Ask the agent why.

---

## Explain-back (25 minutes)

Turn to the person next to you. Each of you has five minutes to:

1. Run `tickets.py` with an age your partner chooses.
2. Point to each condition and say it out loud as a question.
3. Explain the difference between `=` and `==`.
4. Show what happens when you type `twelve`, and read the error out loud.

The listener asks one "what does this line do?" question.

---

## Before next week

- Finish the core lab if you did not get through step 7.
- Keep your `cinema` folder.
- Do [Homework 2](homework-02.md).

## Quick reference

| I want to | Do this |
|---|---|
| Try one line of Python | `python3` with nothing after it, then `exit()` to leave |
| Run my program | `python3 tickets.py` |
| Start the agent | `cmd` in your project folder |
| Stop what the agent is doing | Press `Esc` |
| Stop my program when it is stuck | Press `Ctrl+C` |

| Python | What it does |
|---|---|
| `# text` | a comment: Python skips it |
| `price = 10` | put 10 into the variable `price` |
| `+  -  *  /  //  %  **` | add, subtract, multiply, divide, divide keeping only the whole part, remainder, power |
| `==  !=  <  >  <=  >=` | equal, not equal, less, more, less or equal, more or equal: each gives True or False |
| `type(x)` | which type `x` is |
| `int("12")` | turn text into a whole number |
| `input("Question? ")` | ask the user; the answer is always text |
| `if` / `elif` / `else` | run the first part whose condition is True; run `else` if none is |
