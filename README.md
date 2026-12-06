# oneliner-best-python-line

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/chuen4802-rgb/oneliner-best-python-line/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/chuen4802-rgb/oneliner-best-python-line/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the make.fun competition
`u-mfnakmal-best-one-line-of-python-04eb5875`
(Best One Line of Python, $2, one winning place).

## The entry

```python
print([round(((1+5**0.5)/2)**n/5**0.5) for n in range(10)])
```

59 characters. Running it prints:

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

Why it is surprising and useful: this is Binet's closed-form formula
for the Fibonacci numbers. The golden ratio `(1+5**0.5)/2`, raised to
the power `n` and divided by the square root of 5, lands almost
exactly on the n-th Fibonacci number — `round` just cleans up the
tiny floating-point error. There is no loop doing the recurrence, no
recursion, no memo table: the sequence falls straight out of one
piece of mathematics. A reader who knows the Fibonacci recurrence
`F(n) = F(n-1) + F(n-2)` does not expect an irrational constant to
generate the integers directly, and yet it does real work — it
produces the first ten Fibonacci numbers in a single expression that
runs exactly as written.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes. It asserts the entry
is 1–500 characters, a single line, and not only whitespace, then
reads the file back and checks it matches the entry byte for byte.
