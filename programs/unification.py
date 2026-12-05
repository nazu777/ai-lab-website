# ==================================================
# PROGRAM 9: UNIFICATION IN FIRST ORDER LOGIC
# ==================================================
# Input format:
# Variables: x, y, z (lowercase)
# Constants: John, Mary (uppercase)
# Functions: Father(x), Likes(x, y)
#
# Example:
# P(x, John)
# P(Mary, y)

import re

# Parse an expression into its name and arguments
def parse(expr):
    expr = expr.strip()

    if "(" not in expr:
        return expr, []

    name, args = expr.split("(", 1)
    args = args[:-1]

    parts, depth, start = [], 0, 0

    for i, ch in enumerate(args):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == "," and depth == 0:
            parts.append(args[start:i].strip())
            start = i + 1

    if args.strip():
        parts.append(args[start:].strip())

    return name.strip(), parts


# Check whether a term is a variable
def is_variable(term):
    return re.fullmatch(r"[a-z][A-Za-z0-9_]*", term) is not None


# Apply substitutions recursively
def apply(term, subs):
    if is_variable(term) and term in subs:
        return apply(subs[term], subs)

    name, args = parse(term)

    if args:
        return name + "(" + ", ".join(apply(a, subs) for a in args) + ")"

    return term


# Check whether a variable occurs inside a term
def occurs(var, term, subs):
    term = apply(term, subs)

    if var == term:
        return True

    name, args = parse(term)
    return any(occurs(var, a, subs) for a in args)


# Main unification algorithm
def unify(x, y, subs):

    x = apply(x, subs)
    y = apply(y, subs)

    if x == y:
        return True

    if is_variable(x):
        if occurs(x, y, subs):
            return False
        subs[x] = y
        return True

    if is_variable(y):
        if occurs(y, x, subs):
            return False
        subs[y] = x
        return True

    name1, args1 = parse(x)
    name2, args2 = parse(y)

    if name1 != name2 or len(args1) != len(args2):
        return False

    return all(unify(a, b, subs) for a, b in zip(args1, args2))


# Main program
def main():
    print("UNIFICATION IN FIRST ORDER LOGIC")

    exp1 = input("Enter first expression: ")
    exp2 = input("Enter second expression: ")

    subs = {}

    if unify(exp1, exp2, subs):
        print("\nUnification Successful!")

        print("Substitutions:")
        if subs:
            for var in subs:
                print(var, "=", apply(subs[var], subs))
        else:
            print("No substitutions required.")

        print("Unified Expression:", apply(exp1, subs))

    else:
        print("\nUnification Failed!")


if __name__ == "__main__":
    main()
