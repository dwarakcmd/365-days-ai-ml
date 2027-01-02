# Day 6 Q&A: tuples and sets

Answer in your own words. No answers are provided in this starter.

## Q1. Tuple vs list

What is the main difference between a tuple and a list? Give one example of data you would store in each, and say why.

Answer:
Tuples are immutable meaning it can't be edited once assigned to a variable
Lists are mutable meaning it can be edited after assigning as well

tup = ("UPI",200)
tup[1] = 100 -> This will throw exception (type error)

lis = ["UPI",200]
list[1] = 100 -> This will go through as this is a list

## Q2. Tuple immutability

For `config = ("staging", 3, True)`, what happens when you run `config[0] = "prod"`? Name the error, and say how you would create a changed config instead.

Answer:
Type error because of tuple
let config be created as list like config = ["staging",3,True] or a new tuple prod_config = ["prod",3,True]

## Q3. Sets and duplicates

What does `set(["chrome", "chrome", "firefox", "safari", "chrome"])` contain, and what is its length? Does a set keep the original order or allow indexing like `browsers[0]`? Explain.

Answer:
set -> it removes duplicate and have unique elements
set does not preserve original order and does not allow indexing

## Q4. Membership with in

How do you check whether `"safari"` is in a set called `browsers`? Why is a set a good choice for membership checks and for removing duplicates?

Answer:

convert the browsers set to a list and check whether safari is in there or not
or we can use for loop to check whether safari in browsers: then return True

"safari" in browsers returns True if safari exists, otherwise False. Sets are useful because they provide fast membership checks and automatically remove duplicates.

## Q5. Intersection and difference

For `smoke = {"login", "payment", "search"}` and `regression = {"payment", "search", "profile"}`, what are `smoke & regression` and `smoke - regression`? What do the two operators mean in words?

Answer:
& intersection returns -> payment, search -> returns whether two of them matches and returns them alone
- difference returns -> login -> returns the item which are not in regression but in smoke alone

smoke & regression
{"payment", "search"}

smoke - regression
{"login"}

## Q6. Stretch: compare two suites

Write a function `compare_suites(smoke, regression)` that returns a tuple `(in_both, only_in_smoke)`, where `in_both` is the intersection and `only_in_smoke` is the difference. State the input, your code, and the expected output for the sets in Q5.

Answer:
def compare_suites(smoke, regression):
    in_both = smoke & regression
    only_in_smoke = smoke - regression
    return (in_both, only_in_smoke)

smoke = {"login", "payment", "search"}
regression = {"payment", "search", "profile"}

print(compare_suites(smoke, regression))

## End-of-day report

- Minutes used: 45 / 60
- IG + YT screen time (cap 30): 1 hr 43 min / 30
- Q&A done: 6 / 6
- Git commits: committed
