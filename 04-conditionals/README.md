# Day 4: Conditional Statements

## Why conditionals?
Programs need to make decisions. Conditional statements run different code depending on whether a condition is `True` or `False`.

## Indentation is the syntax
Python has no curly braces. The **indented block** after the colon `:` is the body.

```python
age = 20
if age >= 18:
    print("You can vote")     # inside the if
print("Done")                  # outside the if
```
Use 4 spaces per level and never mix tabs and spaces.

## 1. `if`
```python
if marks >= 35:
    print("Pass")
```

## 2. `if-else`
```python
if marks >= 35:
    print("Pass")
else:
    print("Fail")
```

## 3. `if-elif-else` ladder
Python checks top to bottom and runs the **first** true block only. `elif` is Python's "else if".

```python
if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 35:
    grade = "C"
else:
    grade = "Fail"
```
Order matters. If you check `marks >= 35` first, every passing student gets "C".

## 4. Nested `if`
```python
if age >= 18:
    if has_voter_id:
        print("Can vote")
    else:
        print("Apply for a voter ID first")
```
Often `and` does the same job in one line: `if age >= 18 and has_voter_id:`.

## 5. Chained comparisons and ternary (recap)
```python
if 21 <= age <= 60:
    print("Eligible")

status = "Pass" if marks >= 35 else "Fail"
```

## 6. Truthy and falsy values
Python treats these as `False` in a condition: `0`, `0.0`, `""`, `[]`, `{}`, `None`, `False`. Everything else is `True`.

```python
name = input("Name: ")
if name:                      # same as: if name != ""
    print("Hello", name)
else:
    print("Name cannot be empty")
```

## 7. Membership checks
```python
if day in ("Sat", "Sun"):
    print("Weekend")

if coupon not in valid_coupons:
    print("Invalid coupon")
```

## 8. `match-case` (Python 3.10+)
Python's version of `switch`. There is **no fall-through** and no `break` needed.

```python
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 6 | 7:
        print("Weekend")
    case _:
        print("Other day")
```
- `|` groups several values in one case.
- `_` is the default case.
- Check your version with `python --version`. Below 3.10, use `if-elif`.

## 9. `pass`
An empty block is not allowed. Use `pass` as a placeholder.
```python
if x > 5:
    pass     # TODO: write later
```

## `if-elif` or `match`?
| Use `if-elif` for | Use `match` for |
|---|---|
| Ranges (`marks >= 75`) | Fixed values (`day == 3`) |
| Complex conditions with `and` / `or` | One variable, many options |
| Anything on Python below 3.10 | Cleaner code when there are many cases |

## Practice problem: Cab Fare Calculator

**Scenario:** A local cab service wants a console program to calculate the fare for a ride.

**Task:** Write `cab_fare.py` that takes these inputs:
- Customer name (`str`)
- Vehicle type (`str`): `bike`, `auto` or `car`
- Distance in km (`float`)
- Pickup hour in 24-hour format (`int`, 0 to 23)
- Coupon code (`str`, can be empty)

**Rates (use `match-case` on the vehicle type):**

| Vehicle | Base fare | Rate per km |
|---|---|---|
| bike | 30 | 8 |
| auto | 40 | 12 |
| car | 80 | 18 |

**Distance slabs (use `if-elif-else`):**
- First 5 km: full rate per km
- 5 to 20 km: the first 5 km at full rate, remaining km at 90% of the rate
- Above 20 km: the first 5 km at full rate, next 15 km at 90%, rest at 80%

**Other rules:**
- Night ride (pickup hour from 23 to 4, inclusive): add 25% to the total fare so far
- Coupon `NEW50`: Rs.50 off (fare should never go below the base fare)
- Coupon `SAVE10`: 10% off the final fare
- Any other non-empty coupon: print "Invalid coupon" and continue without a discount
- Invalid vehicle type, distance of 0 or below, or an hour outside 0-23: print an error and stop

**Calculation order:**
1. Base fare + distance charge (with slabs)
2. Night surcharge
3. Coupon discount

**Sample input:**
```
Name: Anitha
Vehicle: car
Distance: 12
Hour: 23
Coupon: NEW50
```

**Calculation:**
- Base 80 + first 5 km (5 x 18 = 90) + next 7 km (7 x 18 x 0.9 = 113.4) = 283.40
- Night surcharge 25%: 283.40 x 1.25 = 354.25
- NEW50: 354.25 - 50 = 304.25

**Expected output:**
```
========= CAB RECEIPT =========
Customer    : Anitha
Vehicle     : Car
Distance    : 12.0 km
Night ride  : Yes
Coupon      : NEW50
Final fare  : 304.25
===============================
```

**Test it with these too:**
- Bike, 3 km, hour 14, no coupon: 30 + 24 = 54.
- Auto, 25 km, hour 10, no coupon: 40 + 60 + 15 x 12 x 0.9 + 5 x 12 x 0.8 = 310.
- Bike, 1 km, hour 14, `NEW50`: the discount would take it below the base fare (30), so the fare stays at 30.
- Vehicle `truck`: should show "Invalid vehicle type".
- Hour 25: should show an error.

**Bonus:**
1. Make the coupon check case-insensitive (`save10` should work too).
2. Add a `is_member` flag and give members free night surcharge.

## Common mistakes
- Forgetting the colon `:` after `if`, `elif`, `else`.
- Wrong or mixed indentation (`IndentationError`).
- Writing `else if` instead of `elif`.
- Comparing with `=` instead of `==`.
- Forgetting that `input()` returns a string, so `distance > 5` fails until you convert it with `float()`.
- Using `match-case` on Python below 3.10.

## Quick check
1. What is the difference between `elif` and a separate `if`?
2. Which of these are falsy: `0`, `"0"`, `[]`, `" "`?
3. Why is `pass` needed in Python?
4. What does `case _:` do in `match`?
5. What happens if you indent the `else` block differently from its `if`?
