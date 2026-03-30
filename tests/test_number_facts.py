"""
Number Facts tests — python tests/test_number_facts.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
passed=0; failed=0
def test(n,r):
    global passed,failed
    if r: print(f"  [PASS] {n}"); passed+=1
    else: print(f"  [FAIL] {n}"); failed+=1
def safe(fn,*args):
    try: return fn(*args)
    except NotImplementedError as e: print(f"\n  [SKIP] {e}\n"); return None
from number_facts import check_prime, get_factors, check_palindrome, get_fizzbuzz

REQUIRED = ["fact","detail","symbol"]

print("\n--- Student 1: check_prime() ---")
r=safe(check_prime,7)
if r:
    test("Returns dict",             isinstance(r,dict))
    test("Has all 3 keys",           all(k in r for k in REQUIRED))
    test("fact='Prime number'",      r["fact"]=="Prime number")
    test("7 → symbol=[Y]",           r["symbol"]=="[Y]")
    test("detail is a string",       isinstance(r["detail"],str))
r2=safe(check_prime,12)
if r2: test("12 → symbol=[N]",       r2["symbol"]=="[N]")
r3=safe(check_prime,1)
if r3: test("1 → symbol=[N]",        r3["symbol"]=="[N]")
r4=safe(check_prime,2)
if r4: test("2 → symbol=[Y]",        r4["symbol"]=="[Y]")

print("\n--- Student 2: get_factors() ---")
r=safe(get_factors,12)
if r:
    test("Returns dict",             isinstance(r,dict))
    test("Has all 3 keys",           all(k in r for k in REQUIRED))
    test("fact='Factors'",           r["fact"]=="Factors")
    test("symbol='[?]'",             r["symbol"]=="[?]")
    test("detail mentions all 6 factors of 12", all(str(x) in r["detail"] for x in [1,2,3,4,6,12]))
r2=safe(get_factors,7)
if r2:
    test("factors of 7 includes 1 and 7", "1" in r2["detail"] and "7" in r2["detail"])
r3=safe(get_factors,1)
if r3: test("factors of 1 is just [1]", "1" in r3["detail"])

print("\n--- Student 3: check_palindrome() ---")
r=safe(check_palindrome,121)
if r:
    test("Returns dict",             isinstance(r,dict))
    test("Has all 3 keys",           all(k in r for k in REQUIRED))
    test("fact='Palindrome'",        r["fact"]=="Palindrome")
    test("121 → symbol=[Y]",         r["symbol"]=="[Y]")
r2=safe(check_palindrome,12)
if r2: test("12 → symbol=[N]",       r2["symbol"]=="[N]")
r3=safe(check_palindrome,0)
if r3: test("0 → symbol=[Y]",        r3["symbol"]=="[Y]")
r4=safe(check_palindrome,9)
if r4: test("single digit → [Y]",    r4["symbol"]=="[Y]")

print("\n--- Student 4: get_fizzbuzz() ---")
r=safe(get_fizzbuzz,15)
if r:
    test("Returns dict",             isinstance(r,dict))
    test("Has all 3 keys",           all(k in r for k in REQUIRED))
    test("fact='FizzBuzz'",          r["fact"]=="FizzBuzz")
    test("15 → symbol=[Y]",          r["symbol"]=="[Y]")
    test("15 detail mentions FizzBuzz", "FizzBuzz" in r["detail"])
r2=safe(get_fizzbuzz,9)
if r2:
    test("9 → symbol=[Y]",           r2["symbol"]=="[Y]")
    test("9 detail mentions Fizz",   "Fizz" in r2["detail"])
r3=safe(get_fizzbuzz,10)
if r3:
    test("10 → symbol=[Y]",          r3["symbol"]=="[Y]")
    test("10 detail mentions Buzz",  "Buzz" in r3["detail"])
r4=safe(get_fizzbuzz,7)
if r4: test("7 → symbol=[N]",        r4["symbol"]=="[N]")

print(f"\n{'='*44}")
print(f"  Results: {passed} passed, {failed} failed")
if failed==0 and passed>0: print("  All tests passed! Ready for Pull Request.")
elif passed==0:             print("  Implement your function first.")
else:                       print("  Fix failing tests before Pull Request.")
print(f"{'='*44}\n")
