"""
=============================================================
  NUMBER FACTS MACHINE  —  number_facts.py  (YOUR file to edit)
=============================================================
Each student writes ONE function.

Every function receives a single integer and returns a dict
with EXACTLY these 3 keys. main.py depends on them:
  {
      "fact":   "Short label",       # str — what this check is
      "detail": "The answer here.",  # str — the actual finding
      "symbol": "[Y]",               # str — [Y] passed, [N] no, [?] neutral
  }

Branch names:
  Student 1 (team leader) → feature/check-prime
  Student 2               → feature/get-factors
  Student 3               → feature/check-palindrome
  Student 4               → feature/get-fizzbuzz
=============================================================
"""


# =============================================================
# STUDENT 1 (team leader) — check_prime()
# Branch: feature/check-prime
# =============================================================
def check_prime(number: int) -> dict:
    """
    Determine whether the number is a prime number.

    A prime number is a whole number greater than 1 that has
    no divisors other than 1 and itself.
      2 is prime (divisible only by 1 and 2)
      7 is prime (divisible only by 1 and 7)
      9 is NOT prime (divisible by 1, 3, and 9)
      1 is NOT prime (special case — not considered prime)
      0 and negatives are NOT prime

    ALGORITHM:
      1. If number < 2: not prime
      2. Check every integer from 2 up to (but not including) number
         If any divides evenly (number % i == 0): not prime
         If none divide evenly: prime
      Tip: you only need to check up to int(number**0.5) + 1 for efficiency

    EXAMPLES:
      check_prime(7)   → prime  (7 has no divisors between 2 and 6)
      check_prime(12)  → not prime  (12 / 2 = 6 exactly)
      check_prime(1)   → not prime  (1 is a special case)
      check_prime(2)   → prime  (smallest prime number)

    RETURN FORMAT — main.py reads all 3 of these keys:
      {
          "fact":   "Prime number",
          "detail": "7 is prime.",
          "symbol": "[Y]",
      }

    SYMBOL RULES:
      "[Y]"  — number IS prime
      "[N]"  — number is NOT prime

    TODO: delete the raise line and write your code.
    """
    raise NotImplementedError(
        "STUDENT 1: check_prime() not done.\n"
        "  Branch: feature/check-prime  |  File: number_facts.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "fact":   "Prime number",    # str — do not change
    #     "detail": detail_string,     # str — e.g. "7 is prime." or "12 is not prime."
    #     "symbol": symbol,            # str — "[Y]" or "[N]"
    # }
    #
    # Concrete example for number=7 (prime):
    # return {
    #     "fact":   "Prime number",
    #     "detail": "7 is prime.",
    #     "symbol": "[Y]",
    # }
    #
    # Concrete example for number=12 (not prime):
    # return {
    #     "fact":   "Prime number",
    #     "detail": "12 is not prime. Smallest factor: 2.",
    #     "symbol": "[N]",
    # }


# =============================================================
# STUDENT 2 — get_factors()
# Branch: feature/get-factors
# =============================================================
def get_factors(number: int) -> dict:
    """
    Find all factors (divisors) of the number and return them as a list.

    A factor is a number that divides evenly into the number:
      12 / 1 = 12  ✓      12 / 2 = 6   ✓      12 / 3 = 4  ✓
      12 / 4 = 3   ✓      12 / 5 = 2.4 ✗      12 / 6 = 2  ✓
    Factors of 12: [1, 2, 3, 4, 6, 12]

    ALGORITHM:
      factors = []
      for i in range(1, abs(number) + 1):   # abs() handles negatives
          if number % i == 0:
              factors.append(i)

    EDGE CASES:
      0 has infinite factors → return detail "0 has infinite factors."
      1 has only [1]
      Negative numbers → use the absolute value

    EXAMPLES:
      get_factors(12)  → factors are [1, 2, 3, 4, 6, 12]  (6 factors)
      get_factors(7)   → factors are [1, 7]                (2 factors — it's prime!)
      get_factors(1)   → factors are [1]                   (1 factor)

    RETURN FORMAT — main.py reads all 3 of these keys:
      {
          "fact":   "Factors",
          "detail": "Factors of 12: [1, 2, 3, 4, 6, 12] (6 factors)",
          "symbol": "[?]",
      }

    SYMBOL RULE: always "[?]" for this check (it is informational, not pass/fail)

    TODO: delete the raise line and write your code.
    """
    raise NotImplementedError(
        "STUDENT 2: get_factors() not done.\n"
        "  Branch: feature/get-factors  |  File: number_facts.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "fact":   "Factors",         # str — do not change
    #     "detail": detail_string,     # str — e.g. "Factors of 12: [1, 2, 3, 4, 6, 12] (6 factors)"
    #     "symbol": "[?]",             # str — always "[?]" for this check
    # }
    #
    # Concrete example for number=12:
    # return {
    #     "fact":   "Factors",
    #     "detail": "Factors of 12: [1, 2, 3, 4, 6, 12] (6 factors)",
    #     "symbol": "[?]",
    # }
    #
    # Concrete example for number=7:
    # return {
    #     "fact":   "Factors",
    #     "detail": "Factors of 7: [1, 7] (2 factors)",
    #     "symbol": "[?]",
    # }


# =============================================================
# STUDENT 3 — check_palindrome()
# Branch: feature/check-palindrome
# =============================================================
def check_palindrome(number: int) -> dict:
    """
    Check whether the number reads the same forwards and backwards.

    A palindrome number looks identical when its digits are reversed:
      121  reversed → 121  ✓ palindrome
      12   reversed → 21   ✗ not a palindrome
      9    reversed → 9    ✓ palindrome (single digit)
      1001 reversed → 1001 ✓ palindrome

    ALGORITHM:
      Convert to string: s = str(abs(number))   # abs() removes any minus sign
      Reverse it:        reversed_s = s[::-1]    # Python slice trick
      Compare:           s == reversed_s

    EXAMPLES:
      check_palindrome(121)  → palindrome
      check_palindrome(12)   → not palindrome
      check_palindrome(0)    → palindrome
      check_palindrome(9)    → palindrome

    RETURN FORMAT — main.py reads all 3 of these keys:
      {
          "fact":   "Palindrome",
          "detail": "121 reads the same forwards and backwards.",
          "symbol": "[Y]",
      }

    SYMBOL RULES:
      "[Y]" — is a palindrome
      "[N]" — is not a palindrome

    TODO: delete the raise line and write your code.
    """
    raise NotImplementedError(
        "STUDENT 3: check_palindrome() not done.\n"
        "  Branch: feature/check-palindrome  |  File: number_facts.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "fact":   "Palindrome",      # str — do not change
    #     "detail": detail_string,     # str — explanation of result
    #     "symbol": symbol,            # str — "[Y]" or "[N]"
    # }
    #
    # Concrete example for number=121 (palindrome):
    # return {
    #     "fact":   "Palindrome",
    #     "detail": "121 reads the same forwards and backwards.",
    #     "symbol": "[Y]",
    # }
    #
    # Concrete example for number=12 (not palindrome):
    # return {
    #     "fact":   "Palindrome",
    #     "detail": "12 reversed is 21. Not a palindrome.",
    #     "symbol": "[N]",
    # }


# =============================================================
# STUDENT 4 — get_fizzbuzz()
# Branch: feature/get-fizzbuzz
# =============================================================
def get_fizzbuzz(number: int) -> dict:
    """
    Apply the classic FizzBuzz rules and return the result.

    RULES:
      Divisible by 15 (both 3 AND 5) → "FizzBuzz"
      Divisible by 3 only             → "Fizz"
      Divisible by 5 only             → "Buzz"
      Divisible by neither            → str(number)

    IMPORTANT: check divisible by 15 FIRST, before 3 or 5,
    otherwise 15 would match the 3 rule and never reach "FizzBuzz".

    EXAMPLES:
      get_fizzbuzz(15) → "FizzBuzz"   (15 is divisible by both 3 and 5)
      get_fizzbuzz(9)  → "Fizz"       (9 is divisible by 3 only)
      get_fizzbuzz(10) → "Buzz"       (10 is divisible by 5 only)
      get_fizzbuzz(7)  → "7"          (not divisible by 3 or 5)
      get_fizzbuzz(0)  → "FizzBuzz"   (0 is divisible by everything)

    RETURN FORMAT — main.py reads all 3 of these keys:
      {
          "fact":   "FizzBuzz",
          "detail": "15 → FizzBuzz (divisible by 3 and 5)",
          "symbol": "[Y]",
      }

    SYMBOL RULES:
      "[Y]" — result is "Fizz", "Buzz", or "FizzBuzz"
      "[N]" — result is just the number (no fizz or buzz)

    TODO: delete the raise line and write your code.
    """
    raise NotImplementedError(
        "STUDENT 4: get_fizzbuzz() not done.\n"
        "  Branch: feature/get-fizzbuzz  |  File: number_facts.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "fact":   "FizzBuzz",        # str — do not change
    #     "detail": detail_string,     # str — e.g. "15 → FizzBuzz (div by 3 and 5)"
    #     "symbol": symbol,            # str — "[Y]" if fizz/buzz/fizzbuzz, "[N]" if plain number
    # }
    #
    # Concrete example for number=15:
    # return {
    #     "fact":   "FizzBuzz",
    #     "detail": "15 → FizzBuzz (divisible by 3 and 5)",
    #     "symbol": "[Y]",
    # }
    #
    # Concrete example for number=9:
    # return {
    #     "fact":   "FizzBuzz",
    #     "detail": "9 → Fizz (divisible by 3)",
    #     "symbol": "[Y]",
    # }
    #
    # Concrete example for number=7:
    # return {
    #     "fact":   "FizzBuzz",
    #     "detail": "7 → 7 (not divisible by 3 or 5)",
    #     "symbol": "[N]",
    # }
