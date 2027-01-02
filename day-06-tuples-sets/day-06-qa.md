# Day 6 Q&A: tuples and sets

Answer in your own words. No answers are provided in this starter.

## Q1. Tuple vs list

What is the main difference between a tuple and a list? Give one example of data you would store in each, and say why.

Answer:

## Q2. Tuple immutability

For `config = ("staging", 3, True)`, what happens when you run `config[0] = "prod"`? Name the error, and say how you would create a changed config instead.

Answer:

## Q3. Sets and duplicates

What does `set(["chrome", "chrome", "firefox", "safari", "chrome"])` contain, and what is its length? Does a set keep the original order or allow indexing like `browsers[0]`? Explain.

Answer:

## Q4. Membership with in

How do you check whether `"safari"` is in a set called `browsers`? Why is a set a good choice for membership checks and for removing duplicates?

Answer:

## Q5. Intersection and difference

For `smoke = {"login", "payment", "search"}` and `regression = {"payment", "search", "profile"}`, what are `smoke & regression` and `smoke - regression`? What do the two operators mean in words?

Answer:

## Q6. Stretch: compare two suites

Write a function `compare_suites(smoke, regression)` that returns a tuple `(in_both, only_in_smoke)`, where `in_both` is the intersection and `only_in_smoke` is the difference. State the input, your code, and the expected output for the sets in Q5.

Answer:

## End-of-day report

- Minutes used: ___ / 60
- IG + YT screen time (cap 30): ___ / 30
- Q&A done: ___ / 6
- Git commits: ___
