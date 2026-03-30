# Student Quick Reference

## 5-step workflow
```
1.  git checkout -b feature/YOUR-BRANCH
2.  Edit number_facts.py — write function, delete raise line
3.  python tests/test_number_facts.py   ← your tests must pass
4.  git add number_facts.py
    git commit -m "Add your_function() — description"
    git push origin feature/YOUR-BRANCH
5.  Open Pull Request on GitHub
```

## Every function must return this exact shape
```python
return {
    "fact":   "Short label",      # str — do not change the label
    "detail": "One sentence.",    # str — the interesting finding
    "symbol": "[Y]",              # str — "[Y]", "[N]", or "[?]"
}
```

## Useful Python
```python
number % 3 == 0           # True if divisible by 3
abs(-12)                  # 12  (removes minus sign)
str(121)[::-1]            # "121"  (reverse a string)
range(1, abs(n) + 1)      # 1, 2, 3 ... abs(n)
int(n**0.5) + 1           # square root + 1 (useful for prime check)
```

## Git cheat sheet
```bash
git status                              # what changed?
git add number_facts.py                 # stage file
git commit -m "message"                 # save checkpoint
git push origin feature/YOUR-BRANCH    # send to GitHub
git branch                              # which branch?
git reset HEAD~1                        # undo last commit
git checkout -- number_facts.py        # discard changes (careful!)
```
