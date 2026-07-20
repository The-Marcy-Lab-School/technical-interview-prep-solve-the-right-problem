# technical-interview-prep-solve-the-right-problem

## Plain English First: A Technical Interview Habit

The one habit that helps you in **every** interview format is being able to say your solution in **plain English before you write a single line of code.**

- In a **live interview**, it shows the interviewer you actually understand the problem.
- In an **automated assessment** (like a GCF / CodeSignal), it keeps you from flailing in code with no plan and burning your clock.

Same skill, both worlds. Today we practice it.

The flow is three moves:

**Plain English → Code → Verify**

---

## The Problem

> Given a list of items, return the one that appears most often.

Examples:

```
solution([1, 2, 2, 3])    ->  2
solution([5])             ->  5
solution([4, 4, 7, 7, 7]) ->  7
```

---

## Move 1: Say it in plain English

Before you touch the keyboard, describe how you'd solve this **to someone who has never programmed.**

**Rule:** no code words. No "loop," no "for," no "dictionary." Just everyday language.

Think about it like a physical task. If someone handed you a stack of cards and asked which value shows up most, what would you actually do?

Questions to answer for yourself, in plain English:

1. How do you keep track of how many times each item shows up?
2. Once you've counted everything, how do you find the winner?

Write your plain-English solution as one or two clear sentences before moving on. If you can say it clearly, the code becomes translation instead of invention.

---

## Move 2: Translate to code

Now turn your plain-English sentences into a working function.

If your English was clear, this step is mostly translation. If you get stuck in the code, go back to your sentence and make it sharper. A fuzzy plan makes fuzzy code.

```python
def solution(items):
    # your code here
    pass
```

---

## Move 3: Verify your own code

No one hands you test cases in a real interview or assessment. You have to write your own to check your work, and the strong move is to **try to break your own code.**

We'll use plain `assert` statements. An `assert` checks that something is true and does nothing if it is. If it's false, the program stops and tells you. No news is good news.

Start with the cases you already know:

```python
assert solution([1, 2, 2, 3]) == 2
assert solution([5]) == 5
print("passed")
```

Now hunt for the cases that break it. Ask the questions a good interviewer would ask:

- What happens with an **empty list**? `solution([])`
- What happens on a **tie**, where two items appear the same number of times? `solution([1, 1, 2, 2])`
- What about a list with **all the same item**? `solution([9, 9, 9])`

Run these against your code. Did it crash? Did it return something reasonable? Did you even decide what the *right* answer is for a tie?

That decision, and catching it before the judge does, is the whole point.

---

## Why this matters

In 2026, interviewers and automated judges reward the same thing: not just "does it run," but "did you verify you're solving the right problem?" A slightly longer solution that handles every edge case beats an elegant one-liner that fails on an empty input.

The plain-English sentence is where that rigor starts. Get the logic clear in words, translate it to code, then break it yourself before anyone else can.

---

## Stretch

Once your solution passes all your own tests, answer these out loud (as you would to an interviewer):

1. What is the time complexity of your solution? Why?
2. How did you decide what to return on a tie? Is there more than one reasonable answer?
3. If the list had ten million items, would your approach still work?
