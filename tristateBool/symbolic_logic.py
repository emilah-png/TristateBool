from .core import TriBool
import sympy as sp

def evaluate_symbolic(expr, assumptions=None):
    try:
        if assumptions:
            result = sp.simplify(sp.Implies(assumptions, expr))
        else:
            result = sp.simplify(expr)

        if result is True:
            return TriBool.TRUE
        elif result is False:
            return TriBool.FALSE
        else:
            return TriBool.PERCHANCE
    except Exception:
        return TriBool.PERCHANCE

def compare_symbolic(lhs, op, rhs, assumptions=None):
    try:
        expr = op(lhs, rhs)
        return evaluate_symbolic(expr, assumptions)
    except Exception:
        return TriBool.PERCHANCE
