"""Reference formula masses using rounded standard atomic weights.

Educational chemical reference only; not a product assay or dosing tool.
Accepts simple neutral elemental formulas (C, H, N, O, S, Cu).
Does not parse salts, isotopic labels, charges, parentheses or mixtures.
"""
import re
from collections import Counter

WEIGHTS = {"C": 12.011, "H": 1.008, "N": 14.007, "O": 15.999, "S": 32.06, "Cu": 63.546}

def composition(formula):
    if not isinstance(formula, str) or not formula:
        raise ValueError("A nonempty neutral formula is required.")
    tokens = re.findall(r"([A-Z][a-z]?)([0-9]*)", formula)
    if "".join(e + n for e, n in tokens) != formula:
        raise ValueError("Unsupported formula syntax.")
    counts = Counter()
    for element, digits in tokens:
        n = int(digits or "1")
        if element not in WEIGHTS or n <= 0:
            raise ValueError("Unsupported element or atom count.")
        counts[element] += n
    return dict(counts)

def average_mass(formula):
    return sum(WEIGHTS[e] * n for e, n in composition(formula).items())

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formula", help="Simple neutral elemental formula")
    args = parser.parse_args()
    print(f"{args.formula}: {average_mass(args.formula):.3f} g/mol (calculated)")
