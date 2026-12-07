# ==========================================================
# PROGRAM 11: BACKWARD REASONING IN FIRST ORDER LOGIC
# ==========================================================
# Example:
# Fact: Human(Ram)
# Rule: Human(x) -> Mortal(x)
# Query: Mortal(Ram)

import re
from itertools import count

# Generates unique variable names for each rule application
variable_count = count()


# ----------------------------------------------------------
# 1. PARSE PREDICATES
# Separates predicate name and its arguments.
# ----------------------------------------------------------

def parse(s):

    match = re.fullmatch(r'\s*(\w+)\s*\((.*?)\)\s*', s)

    if not match:
        raise ValueError("Invalid predicate: " + s)

    name, args = match.groups()
    args = [x.strip() for x in args.split(',')]

    if not all(re.fullmatch(r'[A-Za-z_]\w*', x) for x in args):
        raise ValueError("Invalid argument")

    return name, args


# ----------------------------------------------------------
# 2. CHECK VARIABLES
# Lowercase identifiers represent variables.
# ----------------------------------------------------------

def is_variable(x):
    return x[0].islower()


# ----------------------------------------------------------
# 3. APPLY SUBSTITUTIONS
# Replaces variables using the substitution dictionary.
# ----------------------------------------------------------

def apply(x, subs):

    while x in subs:
        x = subs[x]

    return x


# ----------------------------------------------------------
# 4. UNIFICATION
# Matches two predicates and finds variable substitutions.
# ----------------------------------------------------------

def unify(a, b, subs=None):

    if subs is None:
        subs = {}

    name1, args1 = parse(a)
    name2, args2 = parse(b)

    if name1 != name2 or len(args1) != len(args2):
        return None

    for x, y in zip(args1, args2):

        x = apply(x, subs)
        y = apply(y, subs)

        if x == y:
            continue

        if is_variable(x):
            subs[x] = y

        elif is_variable(y):
            subs[y] = x

        else:
            return None

    return subs


# ----------------------------------------------------------
# 5. SUBSTITUTE
# Replaces variables in a predicate using substitutions.
# ----------------------------------------------------------

def substitute(s, subs):

    name, args = parse(s)

    args = [apply(x, subs) for x in args]

    return name + "(" + ", ".join(args) + ")"


# ----------------------------------------------------------
# 6. STANDARDISE VARIABLES
# Gives rule variables unique names during each application.
# ----------------------------------------------------------

def standardise(rule):

    conditions, conclusion = rule

    variables = {}

    def rename(atom):

        name, args = parse(atom)
        new_args = []

        for x in args:

            if is_variable(x):

                if x not in variables:
                    variables[x] = x + "_" + str(next(variable_count))

                new_args.append(variables[x])

            else:
                new_args.append(x)

        return name + "(" + ", ".join(new_args) + ")"

    return [rename(x) for x in conditions], rename(conclusion)


# ----------------------------------------------------------
# 7. BACKWARD CHAINING
# Starts with the query and recursively proves its conditions.
# ----------------------------------------------------------

def backward_chain(goals, facts, rules, subs, depth=20, level=0):

    if not goals:
        yield subs
        return

    if depth <= 0:
        return

    goal = substitute(goals[0], subs)
    remaining = goals[1:]

    indent = "  " * level

    print(indent + "Trying to prove:", goal)

    # Check whether goal matches an existing fact
    for fact in facts:

        new_sub = unify(goal, fact, subs.copy())

        if new_sub is not None:

            print(indent + "Fact found:", fact)

            yield from backward_chain(
                remaining, facts, rules,
                new_sub, depth, level
            )

    # Search for rules that can prove the goal
    for rule in rules:

        conditions, conclusion = standardise(rule)

        new_sub = unify(goal, conclusion, subs.copy())

        if new_sub is not None:

            print(indent + "Using rule:", conclusion)

            new_goals = conditions + remaining

            yield from backward_chain(
                new_goals, facts, rules,
                new_sub, depth - 1, level + 1
            )


# ----------------------------------------------------------
# 8. MAIN PROGRAM
# Accepts facts, rules and query from the user.
# ----------------------------------------------------------

def main():

    print("\nBACKWARD REASONING IN FIRST ORDER LOGIC")
    print("---------------------------------------")

    facts = []

    n = int(input("\nEnter number of facts: "))

    for i in range(n):

        fact = input("Enter fact: ").strip()
        parse(fact)
        facts.append(fact)

    rules = []

    r = int(input("\nEnter number of rules: "))

    for i in range(r):

        rule = input("Enter rule (A(x) & B(x) -> C(x)): ")

        if rule.count("->") != 1:
            raise ValueError("Invalid rule format")

        left, right = rule.split("->")

        conditions = [x.strip() for x in left.split("&")]
        conclusion = right.strip()

        for condition in conditions:
            parse(condition)

        parse(conclusion)

        rules.append((conditions, conclusion))

    query = input("\nEnter query: ").strip()
    parse(query)

    print("\nInitial Facts:", facts)
    print("\nApplying Backward Chaining...\n")

    # Try to prove the query
    result = next(
        backward_chain([query], facts, rules, {}),
        None
    )

    if result is not None:

        print("\nQUERY PROVED:", query)
        print("Substitutions:", result)

    else:

        print("\nQUERY NOT PROVED:", query)


if __name__ == "__main__":
    main()