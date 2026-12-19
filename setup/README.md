# Day 1: Python Setup and First Program

## What is Python?
Python is a high-level, interpreted, dynamically typed language known for simple, readable syntax. It is used in web development, automation, data science and AI.

## Compiled vs interpreted (quick idea)
- **Java**: compiled to bytecode first, then run on the JVM.
- **Python**: the interpreter reads and runs your code line by line (internally it also creates bytecode, but you don't compile manually).

## Check the installation
```bash
python --version      # or python3 --version
```

## Run a program
```bash
python hello.py
```

## First program
```python
print("Hello, Python!")
```
No class, no `main`, no semicolon needed.

## The print() function
```python
print("Hello")                  # prints and moves to a new line
print("A", "B", "C")            # A B C  (space between values)
print("A", "B", "C", sep="-")   # A-B-C
print("Hello", end=" ")         # stays on the same line
print("World")                  # Hello World
```
- `sep`: what goes between values (default is a space).
- `end`: what goes at the end (default is a new line).

## Escape sequences
| Sequence | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab space |
| `\"` | Double quote inside a string |
| `\\` | Backslash |

## Comments
```python
# single line comment
"""
multi-line comment
(technically a docstring, commonly used for this)
"""
```

## Indentation matters
Python uses indentation (spaces) to define blocks, not curly braces. Wrong indentation gives an `IndentationError`. This will matter from the `if` and loop topics onward.

## Practice problem: Digital Visiting Card

**Scenario:** You are attending a job fair and want to print a digital visiting card in the console.

**Task:** Write `visiting_card.py` that prints:
- Your name
- Role (for example, Java Full Stack Learner)
- City and state
- Email
- GitHub link
- Three skills, each on its own line

**Rules:**
- Use `sep` and `end` at least once.
- Use `\t` for alignment and `\"` to print a quote (for example, your motto).
- Add a comment at the top explaining what the program does.
- Draw a border using string repetition, like `print("=" * 30)`.

**Sample output:**
```
==============================
 Name   : <your name>
 Role   : Java Full Stack Learner
 City   : <city>, Andhra Pradesh
 Email  : <your email>
 GitHub : <your link>
 Skills :
	- Java
	- Python
	- MySQL
 Motto  : "Learn in public"
==============================
```

## Common mistakes
- Mixing quotes incorrectly, like `print("Hello')`.
- Writing `Print` instead of `print` (Python is case-sensitive).
- Extra or missing indentation.
- Running `python hello` instead of `python hello.py`.

## Quick check
1. Is Python compiled or interpreted?
2. What do `sep` and `end` do in `print()`?
3. What happens if you indent a line wrongly?
