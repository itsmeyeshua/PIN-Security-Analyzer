# PIN Security Analyzer

## Background

Last week I left my phone on the kitchen counter for like 5 minutes. Came back to find my little brother scrolling through my photos, laughing his ass off. Turns out he guessed my PIN on the second try. I was using my birth year (2003) and apparently that's stupidly obvious to anyone who knows you.

The next day I was procrastinating on YouTube and stumbled across [this video about phone password security](https://www.youtube.com/watch?v=IL0NKa0EDZk). It completely changed how I think about passwords. The guy explains that it's not just about picking "random" numbers - there's actual math behind what makes a password hard to crack. The goal is to maximize the number of possible combinations an attacker would have to try.

After watching that, I spent an evening coding up this script. Now I can actually figure out the optimal way to structure my passwords based on their length. No more birth years, no more "1234", and definitely no more letting my brother into my phone.

## What This Does

This program calculates the **optimal composition** for a phone password of any length (1-20 digits). It tells you:
- How many distinct digits you should use
- How many times each digit should appear
- The total number of possible passwords with that structure

The goal is to maximize the number of possibilities, making your password harder to crack through brute force or pattern recognition.

## How to Use

```bash
python3 pin_security.py <length>
```

### Examples

```bash
$ python3 pin_security.py 10
Optimal password composition for 10 digits:
7 distinct digits: 
        -3 digits used 2 time(s) each, 
        -4 digits used 1 time(s) each
Number of possibilities: 54,432,000
```

This means that for a 10-digit PIN, you should use 7 different digits in total. Out of those, 3 digits appear twice each, and the remaining 4 digits appear once each.

Example: `121324567`, `8899001234`, `5566771829`

```bash
$ python3 pin_security.py 6
Optimal password composition for 6 digits:
6 distinct characters, each used 1 time(s)
Number of possibilities: 151,200
```

For a 6-digit PIN, the optimal composition is to use 6 distinct digits, no repeats. That means each digit should be unique.

Examples: `123456`, `705918`, `493860`

## Why This Matters

### Bad Password Patterns
- **All same digit** (e.g., "1111"): Only 10 possibilities
- **Sequential** (e.g., "1234"): Easy to guess
- **Too few distinct digits**: Fewer possible combinations

### Good Password Patterns
Following the optimal composition maximizes your security within the constraint of a given password length. The program finds the sweet spot between:
- Using enough distinct digits (more variety = more combinations)
- Repeating digits strategically (some repetition actually increases total possibilities)

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Limitations

- Only works for numeric passwords (0-9)
- Doesn't account for common password patterns people actually use
- Assumes attacker doesn't know your password composition strategy
- Length limited to 1-20 digits (to keep computation reasonable)

## What I Learned

The most surprising thing? Sometimes using fewer distinct digits gives you MORE possible combinations! For example, a 4-digit password is better with 3 distinct numbers (10,080 possibilities) than with 4 distinct numbers (5,040 possibilities).

Now my brother won't be getting into my phone again. At least not easily.