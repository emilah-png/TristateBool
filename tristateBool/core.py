class TriBool:
    TRUE = "true"
    FALSE = "false"
    PERCHANCE = "perchance"

def evaluate(expr_func):
    try:
        result = expr_func()
        if result is True:
            return TriBool.TRUE
        elif result is False:
            return TriBool.FALSE
        else:
            return TriBool.PERCHANCE
    except Exception:
        return TriBool.PERCHANCE
