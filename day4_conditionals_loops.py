"""Day 4 — Five Conditional and Loop Exercises with Self-Tests (Domain 1)."""


def ex1_grade_classifier(score: float) -> str:
    """Classify a numeric score (0–100) into a letter grade."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A+"
    if score >= 80:
        return "A"
    if score >= 70:
        return "B"
    if score >= 60:
        return "C"
    if score >= 50:
        return "D"
    return "F"


def ex2_is_leap_year(year: int) -> bool:
    """Return True if year is a Gregorian leap year."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def ex3_fizzbuzz(n: int) -> list[str]:
    """Generate FizzBuzz sequence from 1 to n."""
    result: list[str] = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def ex4_count_primes_upto(limit: int) -> int:
    """Count prime numbers in [2, limit]."""
    count = 0
    for num in range(2, limit + 1):
        is_prime = True
        d = 2
        while d * d <= num:
            if num % d == 0:
                is_prime = False
                break
            d += 1
        if is_prime:
            count += 1
    return count


def ex5_digit_summary(n: int) -> tuple[int, int]:
    """Return (digit_count, digit_sum) for a non-negative integer."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return (1, 0)
    count = 0
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
        count += 1
    return (count, total)


def run_tests() -> None:
    print("=" * 62)
    print("DAY 4 — 5 CONDITIONAL & LOOP EXERCISES (SELF-TEST RESULTS)")
    print("=" * 62)

    tests = [
        ("Ex1 Grade Classifier", ex1_grade_classifier(92) == "A+" and ex1_grade_classifier(74) == "B" and ex1_grade_classifier(41) == "F"),
        ("Ex2 Leap Year Check", ex2_is_leap_year(2024) is True and ex2_is_leap_year(1900) is False and ex2_is_leap_year(2000) is True),
        ("Ex3 FizzBuzz (1..15)", ex3_fizzbuzz(15)[-1] == "FizzBuzz" and ex3_fizzbuzz(15)[2] == "Fizz" and ex3_fizzbuzz(15)[4] == "Buzz"),
        ("Ex4 Prime Count (<=30)", ex4_count_primes_upto(30) == 10),
        ("Ex5 Digit Summary (9876)", ex5_digit_summary(9876) == (4, 30) and ex5_digit_summary(0) == (1, 0)),
    ]

    passed = 0
    for name, ok in tests:
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print(f"  [{status}] {name}")

    print("-" * 62)
    print(f"Sample Outputs:")
    print(f"  FizzBuzz(15)       : {', '.join(ex3_fizzbuzz(15))}")
    print(f"  Primes <= 30 count : {ex4_count_primes_upto(30)}")
    print(f"  DigitSummary(9876) : {ex5_digit_summary(9876)} (count, sum)")
    print("-" * 62)
    print(f"SUMMARY: {passed}/{len(tests)} exercises PASSED.")
    assert passed == len(tests), "One or more tests failed!"


if __name__ == "__main__":
    run_tests()
