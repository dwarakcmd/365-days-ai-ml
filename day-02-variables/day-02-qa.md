# Day 2 Q&A — variables, data types, input and print (28 Dec 2026)

Write your answers below each question, in your own words and code.
Type them yourself. Wrong answers you fix teach more than copied right ones.

---

## Q1. str vs int
Why does `"5" + "5"` give `"55"` but `5 + 5` gives `10`?

**Your answer:**
first is a string enclosed with "" and second is a integer which gives numerical value

## Q2. type()
What do `type("Login")`, `type(50)` and `type(84.0)` each print?
In a QA report, which type would you store a pass percentage in, and why?

**Your answer:**
<class 'str'>
<class 'int'>
<class 'float'>

In report of QA we would pass float to get perfect accuracy

## Q3. input() trap
This code crashes. Why? Fix it.

```python
passed = input("How many passed? ")
print(passed + 1)
```

**Your answer:**
input given as string and we are trying to add it which will not work

passed = int(input("How many passed? "))
print(passed+1)

This will print what we passed in input in integer

## Q4. f-strings
Write code with `suite = "Payment"`, `total = 20`, `passed = 15` that prints:
`Payment: 15/20 passed, 5 failed`
Use an f-string. Compute the failed count, don't type `5` in the string.

**Your code:**
suite = "Payment"
total = 20
passed = 15
print(f"{suite}: {passed}/{total} passed, {total-passed} failed")

## Q5. Reassigning variables
What does this print, line by line? Why?

```python
status = "FAIL"
status = "PASS"
print(status)
```

**Your answer:**
it prints pass because it picks last status - which is pass

## Q6. Naming (stretch)
Which of these are valid variable names, and which follow Python convention?
`pass_count`, `passCount`, `2nd_test`, `PASS_COUNT`, `class`
For each invalid one, say why.

**Your answer:**

pass_count - This is valid variable names - all 3 of these follow python convention

2nd_test -> Starts with numbers which is not a proper way to create a variable
class -> it's a predefined one and should not be used
PASS_COUNT -> for marking constant and not come under standard variable declerations
passCount -> snakecase is not provided so does not follow python procedures

---

## End-of-day report
- Minutes studied: 30 / 60
- Instagram + YouTube minutes: 45 / 30
- Q&A done: 6 / 6
- Git commits: commited
