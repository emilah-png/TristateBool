from .core import TriBool

def compare_dataset(data, key, comparator):
    if key not in data or data[key] is None:
        return TriBool.PERCHANCE
    try:
        return TriBool.TRUE if comparator(data[key]) else TriBool.FALSE
    except Exception:
        return TriBool.PERCHANCE
