
# ==========================================================
# PROGRAM 11: FORWARD REASONING IN FIRST ORDER LOGIC
# WITH PPT-STYLE INFERENCE GRAPH
# ==========================================================

import re


# ----------------------------------------------------------
# 1. PARSE PREDICATES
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
# ----------------------------------------------------------

def apply(x, subs):

    while x in subs:
        x = subs[x]

    return x


# ----------------------------------------------------------
# 4. UNIFICATION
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
# ----------------------------------------------------------

def substitute(s, subs):

    name, args = parse(s)

    args = [apply(x, subs) for x in args]

    return name + "(" + ", ".join(args) + ")"


# ----------------------------------------------------------
# 6. MATCH CONDITIONS
# Finds substitutions satisfying all rule premises.
# Also records the facts used for each match.
# ----------------------------------------------------------

def match_conditions(conditions, facts):

    results = [({}, [])]

    for condition in conditions:

        new_results = []

        for sub, matched_facts in results:

            for fact in facts:

                new_sub = unify(condition, fact, sub.copy())

                if new_sub is not None:

                    new_results.append(
                        (new_sub, matched_facts + [fact])
                    )

        results = new_results

        if not results:
            break

    return results


# ----------------------------------------------------------
# 7. FORWARD CHAINING
# Repeatedly applies rules to derive new facts.
# ----------------------------------------------------------

def forward_chain(facts, rules):

    # Remove duplicate initial facts
    facts = list(dict.fromkeys(facts))

    initial_facts = facts.copy()

    # Stores supporting facts for every derived fact
    derivations = {}

    changed = True

    while changed:

        changed = False

        for conditions, conclusion in rules:

            substitutions = match_conditions(conditions, facts)

            for sub, matched_facts in substitutions:

                new_fact = substitute(conclusion, sub)

                if new_fact not in facts:

                    facts.append(new_fact)

                    derivations[new_fact] = matched_facts

                    print("Derived:", new_fact)

                    changed = True

    return initial_facts, facts, derivations


# ----------------------------------------------------------
# 8. PRINT BOXES
# Displays multiple facts horizontally.
# ----------------------------------------------------------

def print_boxes(items, width=26, gap=3):

    if not items:
        return

    top = []
    middle = []
    bottom = []

    for item in items:

        text = item.center(width - 2)

        top.append("+" + "-" * (width - 2) + "+")
        middle.append("|" + text + "|")
        bottom.append("+" + "-" * (width - 2) + "+")

    print((" " * gap).join(top))
    print((" " * gap).join(middle))
    print((" " * gap).join(bottom))


# ----------------------------------------------------------
# 9. DISPLAY CONNECTIONS
# Shows which facts produce a derived fact.
# ----------------------------------------------------------

def display_connections(fact, derivations):

    parents = derivations.get(fact, [])

    for parent in parents:

        print("       " + parent)
        print("             |")
        print("             +--------------------> " + fact)


# ----------------------------------------------------------
# 10. DISPLAY PPT-STYLE INFERENCE GRAPH
# ----------------------------------------------------------

def display_graph(initial_facts, final_facts, derivations, query):

    # Intermediate facts: derived facts except final query
    middle_facts = [
        fact for fact in final_facts
        if fact in derivations and fact != query
    ]

    print("\n")
    print("=" * 110)
    print("                    FORWARD CHAINING PROOF")
    print("=" * 110)

    # LEVEL 0: INITIAL FACTS
    print("\n\n                    LEVEL 0 : INITIAL FACTS\n")

    print_boxes(initial_facts, width=25, gap=2)

    # LEVEL 1: DERIVED FACTS
    print("\n\n                    LEVEL 1 : DERIVED FACTS\n")

    print_boxes(middle_facts, width=30, gap=3)

    # Show incoming connections to intermediate facts
    print("\n\n                    CONNECTIONS TO LEVEL 1")
    print("-" * 110)

    for fact in middle_facts:

        print("\n  DERIVED FACT:", fact)

        for parent in derivations.get(fact, []):

            print("       " + parent)
            print("             |")
            print("             +--------------------> " + fact)

    # LEVEL 2: FINAL CONCLUSION
    print("\n\n                    LEVEL 2 : FINAL CONCLUSION\n")

    print_boxes([query], width=36, gap=2)

    # Show all facts supporting final conclusion
    print("\n\n                    CONNECTIONS TO FINAL CONCLUSION")
    print("-" * 110)

    display_connections(query, derivations)

    # Final proof tree
    print("\n\n                    COMPLETE PROOF TREE")
    print("-" * 110)

    def show_tree(fact, prefix="", is_last=True, path=None):

        if path is None:
            path = set()

        connector = "└── " if is_last else "├── "

        print(prefix + connector + fact)

        if fact in path:
            return

        parents = derivations.get(fact, [])
        new_path = path | {fact}

        for i, parent in enumerate(parents):

            show_tree(
                parent,
                prefix + ("    " if is_last else "│   "),
                i == len(parents) - 1,
                new_path
            )

    show_tree(query)

    print("\n" + "=" * 110)
    print("                         QUERY PROVED")
    print("=" * 110)


# ----------------------------------------------------------
# 11. MAIN PROGRAM
# ----------------------------------------------------------

def main():

    print("\nFORWARD REASONING IN FIRST ORDER LOGIC")
    print("--------------------------------------")

    # Input facts
    facts = []

    n = int(input("\nEnter number of facts: "))

    for i in range(n):

        fact = input("Enter fact: ").strip()

        parse(fact)
        facts.append(fact)

    # Input rules
    rules = []

    r = int(input("\nEnter number of rules: "))

    for i in range(r):

        rule = input(
            "Enter rule (A(x) & B(x) -> C(x)): "
        ).strip()

        if rule.count("->") != 1:
            raise ValueError("Invalid rule format")

        left, right = rule.split("->")

        conditions = [
            x.strip() for x in left.split("&")
        ]

        conclusion = right.strip()

        for condition in conditions:
            parse(condition)

        parse(conclusion)

        rules.append((conditions, conclusion))

    # Input query
    query = input("\nEnter query: ").strip()

    parse(query)

    print("\nInitial Facts:", facts)

    print("\nApplying Forward Chaining...\n")

    initial_facts, final_facts, derivations = forward_chain(
        facts, rules
    )

    # Display final knowledge base
    print("\n========== FINAL KNOWLEDGE BASE ==========")

    for fact in final_facts:
        print(fact)

    # Check whether query is proved
    proved_fact = None

    for fact in final_facts:

        if unify(query, fact) is not None:
            proved_fact = fact
            break

    print("\n========== QUERY RESULT ==========")

    if proved_fact is not None:

        print("QUERY PROVED:", query)

        display_graph(
            initial_facts,
            final_facts,
            derivations,
            proved_fact
        )

    else:

        print("QUERY NOT PROVED:", query)


# ----------------------------------------------------------
# 12. PROGRAM EXECUTION
# ----------------------------------------------------------

if __name__ == "__main__":
    main()
