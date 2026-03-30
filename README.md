# Number Facts Machine

> A collaborative Python project for 4 students learning Git branches and Pull Requests.

---

## What It Does

User enters any integer. Four functions each find something interesting
about it. Results are displayed in a clean report.

```
  Facts about 12:
  ──────────────────────────────────────────────────
  [N]  Prime number           12 is not prime. Smallest factor: 2.
  [?]  Factors                Factors of 12: [1, 2, 3, 4, 6, 12] (6 factors)
  [N]  Palindrome             12 reversed is 21. Not a palindrome.
  [N]  FizzBuzz               12 → Fizz (divisible by 3)
```

---

## Student Assignments

| Student | Function | Branch |
|---------|----------|--------|
| Team leader (Student 1) | `check_prime()` | `feature/check-prime` |
| Student 2 | `get_factors()` | `feature/get-factors` |
| Student 3 | `check_palindrome()` | `feature/check-palindrome` |
| Student 4 | `get_fizzbuzz()` | `feature/get-fizzbuzz` |

---

## How This Repo Works — The Big Picture

```
TEACHER'S REPO (source — students never push here)
          |
          |  Team leader FORKS to their own GitHub
          v
TEAM LEADER'S REPO (everyone works here)
          |-- Student 1 → check_prime()      → pushes branch → PR
          |-- Student 2 → get_factors()      → pushes branch → PR
          |-- Student 3 → check_palindrome() → pushes branch → PR
          └-- Student 4 → get_fizzbuzz()     → pushes branch → PR
                    Team leader reviews and merges each PR
```

---

## Step-by-Step Git Workflow

### Teacher — once before class
```bash
bash create-number-facts-machine.sh
```

---

### Team Leader (Student 1) — setup for the team

**Step 1 — Fork the teacher's repo**

WHY: Creates your team's workspace. Teacher's original stays clean.

- Teacher's repo → **Fork** → **Create fork**

**Step 2 — Add teammates as collaborators**

WHY: Gives teammates write permission to push their branches.

- Your fork → **Settings** → **Collaborators** → **Add people**
- Each teammate: check email → **Accept invitation**

**Step 3 — Share YOUR fork URL**
```
https://github.com/YOUR_USERNAME/number-facts-machine
```

**Step 4 — Clone to your laptop**

WHY: Downloads the repo so you can edit files and run Python.
```bash
git clone https://github.com/YOUR_USERNAME/number-facts-machine.git
cd number-facts-machine
```

**Step 5 — Create your feature branch**

WHY: Your private workspace. No risk of breaking main.
```bash
git checkout -b feature/check-prime
```

**Step 6 — Confirm your branch**
```bash
git branch   # should show: * feature/check-prime
```

**Step 7 — Write your function in number_facts.py**

WHY: This is your coding task. Read the docstring fully.
```bash
code number_facts.py
```

**Step 8 — Test your function**
```bash
python tests/test_number_facts.py
```

**Step 9 — Run the full program**
```bash
python main.py
```

**Step 10 — Stage, commit, push**
```bash
git add number_facts.py
git commit -m "Add check_prime() — returns prime status with symbol"
git push origin feature/check-prime
```

**Step 11 — Open a Pull Request**

WHY: Formal request to merge. Team leader reviews before it joins main.

- Team leader's repo → yellow banner → **Compare & pull request** → fill template → **Create**

---

### Students 2, 3, 4 — same steps, your own branch
```bash
git checkout -b feature/get-factors        # Student 2
git checkout -b feature/check-palindrome   # Student 3
git checkout -b feature/get-fizzbuzz       # Student 4
```

---

### Team Leader — after all 4 PRs merged
```bash
git checkout main && git pull origin main
python main.py --demo
```

---

## Running the Program
```bash
python main.py          # interactive
python main.py --demo   # demo on preset numbers
```
