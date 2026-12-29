# Day 1 Q&A — for and while loops (27 Dec 2026)

Write your answers below each question, in your own words and code.
Type them yourself. Wrong answers you fix teach more than copied right ones.

---

## Q1. for vs while
When would you choose a `for` loop, and when a `while` loop?
Give one QA example for each.

**Your answer:**
for loop iterates over items like list or range
while loop repeats until a specific condition is met

def numbers_with_for():
    """Return a list [1, 2, ..., 10] built with a for loop."""
    # TODO: your for loop here
    numbers = []
    for num in range(1,11):
        numbers.append(num)
    return numbers


def numbers_with_while():
    """Return a list [1, 2, ..., 10] built with a while loop.
    Remember to increase your counter, or it never ends."""
    # TODO: your while loop here
    numbers = []
    num=1
    while num <=10:
        numbers.append(num)
        num+=1
    return numbers

## Q2. range()
What does `range(1, 11)` produce? Why does it stop before 11?
What does `range(0, 10, 2)` produce?

**Your answer:**
range(1,11): It starts from 1 and stops at 10 when we gave 11, because 11 is exclusive in range function
range(0,10,2): It starts at 0 and go through 9 but step up is 2 => so (0,2,4,6,8)

## Q3. Infinite loop
This code never ends. Why? Fix it.

```python
count = 1
while count <= 10:
    print(count)
```

**Your answer:**
Count mentioned is 1 and it always satisfies count <=10 and never ends because we have not given incremental operators (count+=1) also no break so it will not break and its never ending loop

count = 1
while count<=10:
    print(count)
    count+=1

## Q4. Counting with a loop
Write code that counts how many test results are "PASS" in:
`results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]`
Expected output: `3`

**Your code:**
results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]
def count_results(results):
    pass_count = 0
    fail_count = 0
    for result in results:
        if result == "PASS":
            pass_count+=1
        elif result == "FAIL":
            fail_count+=1
    return(pass_count,fail_count) 
print(count_results(results))

## Q5. break and continue
What is the difference between `break` and `continue`?
Write a loop that prints 1 to 10 but skips 5, and stops completely at 8.

**Your answer:**
break: stops the loop when it's called
continue: continues the loop basically skips if it sees particular condition

for i in range(1,11):
    if i == 5:
        continue
    if i == 8:
        break
    print(i)

## Q6. Nested loops (stretch)
Print this pattern using loops:

```
*
**
***
****
*****
```

**Your code:**
for row in range(1,6):
    for col in range(row):
        print("*", end="")

    print()

---

## End-of-day report
- Minutes studied: 30 / 60
- Instagram + YouTube minutes: 1hr 44 min / 30
- Q&A done: 6 / 6
- Git commits: commited
