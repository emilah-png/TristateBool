from .core import TriBool
import math
import numbers

def safe_compare(val1, val2, op):
    try:
        if any(map(_is_uncertain, [val1, val2])):
            return TriBool.PERCHANCE
        return TriBool.TRUE if op(val1, val2) else TriBool.FALSE
    except Exception:
        return TriBool.PERCHANCE

def check_sqrt(val):
    try:
        if isinstance(val, numbers.Number):
            if val < 0:
                return TriBool.PERCHANCE
            return TriBool.TRUE if math.sqrt(val) > 0 else TriBool.FALSE
        return TriBool.PERCHANCE
    except:
        return TriBool.PERCHANCE

def check_division(numerator, denominator):
    try:
        if denominator == 0 or _is_uncertain(denominator):
            return TriBool.PERCHANCE
        return TriBool.TRUE if numerator / denominator else TriBool.FALSE
    except:
        return TriBool.PERCHANCE

def check_log(val):
    try:
        if val <= 0 or _is_uncertain(val):
            return TriBool.PERCHANCE
        math.log(val)
        return TriBool.TRUE
    except:
        return TriBool.PERCHANCE

def _is_uncertain(x):
    return (
        x is None
        or isinstance(x, float) and (math.isnan(x) or math.isinf(x))
        or hasattr(x, "__iter__") and any(_is_uncertain(i) for i in x)
    )
