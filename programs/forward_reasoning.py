# ==========================================================
# PROGRAM 11: FORWARD REASONING IN FIRST ORDER LOGIC
# ==========================================================
# Example:
# Fact: Human(Ram)
# Rule: Human(x) -> Mortal(x)
# Query: Mortal(Ram)

import re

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
# 6. MATCH CONDITIONS
# Finds substitutions satisfying all rule conditions.
# ----------------------------------------------------------

def match_conditions(conditions, facts):

    results = [{}]

    for condition in conditions:

        new_results = []

        for sub in results:
            for fact in facts:

                new_sub = unify(condition, fact, sub.copy())

                if new_sub is not None:
                    new_results.append(new_sub)

        results = new_results

        if not results:
            break

    return results


# ----------------------------------------------------------
# 7. FORWARD CHAINING
# Applies rules repeatedly until no new facts are generated.
# ----------------------------------------------------------

def forward_chain(facts, rules):

    facts = list(facts)

    changed = True

    while changed:

        changed = False

        for conditions, conclusion in rules:

            substitutions = match_conditions(conditions, facts)

            for sub in substitutions:

                new_fact = substitute(conclusion, sub)

                if new_fact not in facts:

                    facts.append(new_fact)
                    print("Derived:", new_fact)

                    changed = True

    return facts


# ----------------------------------------------------------
# 8. MAIN PROGRAM
# Accepts facts, rules and query from the user.
# ----------------------------------------------------------

def main():

    print("\nFORWARD REASONING IN FIRST ORDER LOGIC")
    print("--------------------------------------")

    facts = []

    n = int(input("\nEnter number of facts: "))

    for i in range(n):
        facts.append(input("Enter fact: ").strip())

    rules = []

    r = int(input("\nEnter number of rules: "))

    for i in range(r):

        rule = input("Enter rule (A(x) & B(x) -> C(x)): ")

        if rule.count("->") != 1:
            raise ValueError("Invalid rule format")

        left, right = rule.split("->")

        conditions = [x.strip() for x in left.split("&")]
        conclusion = right.strip()

        # Validate predicates
        for condition in conditions:
            parse(condition)

        parse(conclusion)

        rules.append((conditions, conclusion))

    query = input("\nEnter query: ").strip()
    parse(query)

    print("\nInitial Facts:", facts)
    print("\nApplying Forward Chaining...\n")

    final_facts = forward_chain(facts, rules)

    print("\nFinal Knowledge Base:")

    for fact in final_facts:
        print(fact)

    # Query can also contain variables
    proved = any(unify(query, fact) is not None for fact in final_facts)

    if proved:
        print("\nQUERY PROVED:", query)
    else:
        print("\nQUERY NOT PROVED:", query)


if __name__ == "__main__":
    main()