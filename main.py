"""
=============================================================
  NUMBER FACTS MACHINE  —  main.py  (Manager file — do not edit)
=============================================================
User enters any integer. Four functions each discover one
interesting fact about it and return a result dict.

Student assignments in number_facts.py:
  Student 1 (team leader) → check_prime()      branch: feature/check-prime
  Student 2               → get_factors()      branch: feature/get-factors
  Student 3               → check_palindrome() branch: feature/check-palindrome
  Student 4               → get_fizzbuzz()     branch: feature/get-fizzbuzz

Each function receives the number (int) and returns a dict.
main.py reads: result["fact"], result["detail"], result["symbol"]

Run:
  python main.py           interactive — keep asking for numbers
  python main.py --demo    run demo on numbers 1, 2, 7, 12, 121, 15
=============================================================
"""
import sys
from number_facts import check_prime, get_factors, check_palindrome, get_fizzbuzz

def print_header():
    print("\n" + "="*54)
    print("   NUMBER FACTS MACHINE")
    print("   Enter any number to discover its secrets!")
    print("="*54 + "\n")

def get_number():
    while True:
        raw = input("  Enter an integer (or 'quit'): ").strip()
        if raw.lower() == "quit": return None
        if raw.lstrip("-").isdigit(): return int(raw)
        print("  Please enter a whole number.\n")

def print_results(number, results):
    # main.py reads: r["fact"], r["detail"], r["symbol"] from each result
    print(f"\n  {'─'*50}")
    print(f"   Facts about {number}:")
    print(f"  {'─'*50}")
    for r in results:
        print(f"  {r['symbol']}  {r['fact']:<22}  {r['detail']}")
    print(f"  {'─'*50}\n")

def run_demo():
    demo_numbers = [1, 2, 7, 12, 121, 15, 100, 0]
    print("\n  === DEMO MODE ===\n")
    for n in demo_numbers:
        results = [
            check_prime(n),
            get_factors(n),
            check_palindrome(n),
            get_fizzbuzz(n),
        ]
        print_results(n, results)

if __name__ == "__main__":
    args = sys.argv[1:]
    print_header()
    if "--demo" in args:
        run_demo()
    else:
        print("  Type any integer to see its facts. Type 'quit' to exit.\n")
        while True:
            n = get_number()
            if n is None:
                print("\n  Goodbye!\n"); break
            results = [
                check_prime(n),
                get_factors(n),
                check_palindrome(n),
                get_fizzbuzz(n),
            ]
            print_results(n, results)
