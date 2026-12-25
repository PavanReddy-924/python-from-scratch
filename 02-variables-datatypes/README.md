# Day 2: Variables and Data Types

## What is a variable?
A variable is a name that refers to a value stored in memory. In Python you don't declare a type. You just assign a value.

```python
age = 22
name = "Ravi"
```

Python figures out the type from the value. This is called **dynamic typing**.

```python
x = 10        # int
x = "ten"     # now it's a str, and that's allowed
```

## Built-in data types
| Type | Example | Used for |
|---|---|---|
| `int` | `units = 160` | Whole numbers (no size limit) |
| `float` | `rate = 6.5` | Decimal numbers |
| `str` | `city = "Chirala"` | Text |
| `bool` | `paid = True` | `True` or `False` |
| `NoneType` | `coupon = None` | "No value" |

Note that `True`, `False` and `None` start with a capital letter.

Collections like `list`, `tuple`, `set` and `dict` come in later days.

## Checking the type
```python
price = 499.99
print(type(price))     # <class 'float'>
print(isinstance(price, float))   # True
```

## Rules for naming variables
- Can contain letters, digits and `_`.
- Cannot start with a digit.
- Cannot be a keyword (`class`, `if`, `for`...).
- Case-sensitive: `age` and `Age` are different.
- Convention: **snake_case**, like `previous_reading`.
- Constants are written in UPPER_CASE, like `GST_RATE = 0.18`. Python doesn't enforce this. It is only a convention.

## Multiple assignment
```python
a, b, c = 1, 2, 3
x = y = 0
a, b = b, a      # swap without a temp variable
```

## Type conversion (casting)
```python
int("25")        # 25
float("6.5")     # 6.5
str(100)         # "100"
int(9.99)        # 9 (decimal part is cut, not rounded)
bool(0)          # False
bool("hi")       # True
```
Invalid conversions raise an error: `int("abc")` gives a `ValueError`.

## Printing with f-strings
```python
name = "Ravi"
total = 1040
print(f"Customer: {name}, Total: {total}")
print(f"Total: {total:.2f}")      # 1040.00
```
f-strings are the cleanest way to mix text and variables.

## Two things that trip people up
```python
print("5" + 2)       # TypeError: can't add str and int
print(5 / 2)         # 2.5 (always a float in Python 3)
print(5 // 2)        # 2   (floor division)
```

## Practice problem: Online Shopping Bill

**Scenario:** A small online store wants a simple program that prints the bill for one product.

**Task:** Write `shopping_bill.py` that stores:
- Customer name (`str`)
- Product name (`str`)
- Price per item (`float`)
- Quantity (`int`)
- Discount percentage (`int`)
- Is the customer a member? (`bool`)

Then calculate:
- Subtotal = price x quantity
- Discount amount = subtotal x discount / 100
- GST at 18% on the discounted amount
- Final amount

Print a neat bill.

**Rules:**
- Keep GST rate as an UPPER_CASE constant.
- Use f-strings with 2 decimal places for money.
- Use snake_case names.
- Print the type of any two variables using `type()`.

**Sample values:** price = 499.99, quantity = 3, discount = 10

**Sample output:**
```
=========== SHOPPING BILL ===========
Customer   : <name>
Product    : <product>
Price      : 499.99
Quantity   : 3
Subtotal   : 1499.97
Discount   : 150.00
GST (18%)  : 242.99
Final      : 1592.96
Member     : Yes
======================================
```

**Bonus:**
1. Print "Yes" or "No" for membership using a conditional expression: `"Yes" if is_member else "No"`.
2. Give members an extra 5% off before GST.

## Common mistakes
- Using a variable before assigning it (`NameError`).
- Adding a `str` and an `int` without converting.
- Writing `true` instead of `True`.
- Expecting `int(9.99)` to round. It cuts the decimal.
- Using a keyword like `class` or `list` as a variable name.

## Quick check
1. What is dynamic typing?
2. What is the output of `type(5 / 2)`?
3. What is the difference between `/` and `//`?
4. What does `bool("")` return?
