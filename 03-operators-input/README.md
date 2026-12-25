# Day 3: Operators and User Input

## What is an operator?
An operator performs an action on values (called operands).

```python
total = 10 + 5    # + is the operator, 10 and 5 are operands
```

## Types of operators

### 1. Arithmetic
| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | Add | `10 + 3` | 13 |
| `-` | Subtract | `10 - 3` | 7 |
| `*` | Multiply | `10 * 3` | 30 |
| `/` | Divide (always float) | `10 / 3` | 3.3333... |
| `//` | Floor division | `10 // 3` | 3 |
| `%` | Remainder (modulus) | `10 % 3` | 1 |
| `**` | Power | `2 ** 5` | 32 |

Real use of `//` and `%`: convert 3725 seconds to hours, minutes and seconds.
```python
seconds = 3725
hours = seconds // 3600            # 1
minutes = (seconds % 3600) // 60   # 2
secs = seconds % 60                # 5
```

Floor division with negatives rounds **down**: `-7 // 2` is `-4`, not `-3`.

### 2. Comparison (give `True` or `False`)
`==` `!=` `>` `<` `>=` `<=`

Python allows **chained comparisons**:
```python
age = 25
print(21 <= age <= 60)    # True
```
This is not possible in Java. In Python it is clean and normal.

### 3. Logical
| Operator | Meaning |
|---|---|
| `and` | True only if both are true |
| `or` | True if at least one is true |
| `not` | Reverses the result |

```python
eligible = age >= 21 and salary >= 25000
```
`and` and `or` are short-circuit: the right side is skipped if the result is already known.

### 4. Assignment
`=` `+=` `-=` `*=` `/=` `//=` `%=` `**=`

```python
total = 100
total += 20     # 120
```
Python has **no** `++` or `--`. Use `x += 1`.

### 5. Identity and membership
```python
a = [1, 2]
b = [1, 2]
print(a == b)      # True  (same value)
print(a is b)      # False (different objects)

print("a" in "java")          # True
print(5 not in [1, 2, 3])     # True
```
- `==` compares values.
- `is` compares whether two names point to the same object.

### 6. Ternary (conditional expression)
```python
result = "Pass" if marks >= 35 else "Fail"
```

## Operator precedence (high to low)
1. `()` brackets
2. `**`
3. `*` `/` `//` `%`
4. `+` `-`
5. Comparisons, `in`, `is`
6. `not`
7. `and`
8. `or`

When in doubt, use brackets.

## Taking user input
```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))
salary = float(input("Enter your salary: "))

print(f"Hello {name}, age {age}, salary {salary}")
```

**`input()` always returns a string**, even if the user types a number. You must convert it:

```python
a = input("Enter a number: ")    # "5"
print(a + a)                     # "55"  (string joining, not 10)

a = int(input("Enter a number: "))
print(a + a)                     # 10
```

Read several values in one line:
```python
x, y = map(int, input("Enter two numbers: ").split())
```

## Practice problem: Scholarship Eligibility and Fee Calculator

**Scenario:** A college office wants a quick console tool to check scholarship eligibility and the fee a student has to pay.

**Task:** Write `scholarship_checker.py` that takes these inputs:
- Student name (`str`)
- Percentage of marks (`float`)
- Attendance percentage (`float`)
- Annual family income (`int`)
- Yearly tuition fee (`int`)

Eligibility: the student gets the scholarship only if **all** of these are true:
- Marks are at least 75
- Attendance is at least 80
- Family income is at most 250000

If eligible, the scholarship is 40% of the tuition fee. If not, it is 0.

Calculate:
- Scholarship amount
- Fee to be paid = tuition fee - scholarship
- Fee per month (12 months)

**Rules:**
- Use `input()` with proper type conversion.
- Use comparison and logical operators to store eligibility in a `bool`.
- Use the ternary expression for the scholarship amount and the "Eligible" / "Not Eligible" text.
- Use f-strings with 2 decimal places for money.

**Sample input:**
```
Name: Anitha
Marks: 82.5
Attendance: 88
Income: 180000
Tuition fee: 60000
```

**Expected output:**
```
======= SCHOLARSHIP REPORT =======
Student        : Anitha
Marks          : 82.50
Attendance     : 88.00
Family income  : 180000
Status         : Eligible
Tuition fee    : 60000.00
Scholarship    : 24000.00
Fee to pay     : 36000.00
Per month      : 3000.00
==================================
```

**Test it with these too:**
- Marks 74.9, other values same: Not Eligible.
- Attendance 80 exactly, marks 75 exactly, income 250000 exactly: Eligible (boundaries are inclusive).
- Income 250001: Not Eligible.

**Bonus:**
1. Use a chained comparison to check if marks are valid (`0 <= marks <= 100`) and print a warning if not.
2. Print the fee-to-pay as a percentage of the tuition fee.

## Common mistakes
- Forgetting that `input()` returns a string, so `"5" + "3"` gives `"53"`.
- Using `=` instead of `==` in comparisons.
- Writing `x++`. It's a syntax error in Python.
- Using `is` to compare numbers or strings instead of `==`.
- Mixing up `and` / `or` in eligibility conditions.

## Quick check
1. What is the output of `7 // 2`, `7 % 2` and `7 / 2`?
2. What is the difference between `==` and `is`?
3. Why does `input("x: ") + input("y: ")` join the numbers instead of adding them?
4. What does `2 ** 3 ** 2` give? (Hint: `**` is evaluated right to left)
