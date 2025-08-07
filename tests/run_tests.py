from tristateBool import (
    evaluate,
    check_sqrt,
    check_division,
    check_log,
    safe_compare,
    compare_dataset,
    evaluate_symbolic,
    compare_symbolic,
    TriBool,
)
import math
import sympy as sp

print("=== TriBool Tests ===\n")

# Basic
print("2 > 0:", evaluate(lambda: 2 > 0))
print("-2 > 0:", evaluate(lambda: -2 > 0))

# Sqrt
print("sqrt(-4):", check_sqrt(-4))
print("sqrt(0):", check_sqrt(0))
print("sqrt(4):", check_sqrt(4))

# Division
print("1 / 2:", check_division(1, 2))
print("1 / 0:", check_division(1, 0))

# Log
print("log(1):", check_log(1))
print("log(0):", check_log(0))
print("log(-5):", check_log(-5))

# Floating point
print("compare NaN > 5:", safe_compare(math.nan, 5, lambda a, b: a > b))
print("compare inf > 5:", safe_compare(math.inf, 5, lambda a, b: a > b))
print("compare 5 > inf:", safe_compare(5, math.inf, lambda a, b: a > b))

# Data logic
data = {"a": 10, "b": None, "c": float("nan")}
print("a > 5:", compare_dataset(data, "a", lambda x: x > 5))
print("b > 5:", compare_dataset(data, "b", lambda x: x > 5))
print("c > 5:", compare_dataset(data, "c", lambda x: x > 5))
print("missing > 5:", compare_dataset(data, "d", lambda x: x > 5))

# Symbolic logic
x = sp.Symbol('x')
print("x > 0:", compare_symbolic(x, sp.Gt, 0))
assumption = sp.Q.positive(x)
print("x > 0 under assumption x is positive:", compare_symbolic(x, sp.Gt, 0, assumptions=assumption))
print("sqrt(x^2) > 0:", evaluate_symbolic(sp.sqrt(x**2) > 0))
print("x**2 == 4:", evaluate_symbolic(sp.Eq(x**2, 4)))

print("\n=== Done ===")
