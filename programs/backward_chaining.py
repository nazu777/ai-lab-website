# ==========================================================
# BACKWARD REASONING IN FIRST ORDER LOGIC (PPT-STYLE PROOF TREE)
# ----------------------------------------------------------
# HOW TO USE (read this first)
# ----------------------------------------------------------
# 1. Install the drawing library once:   pip install matplotlib
# 2. Run:                                python backward_chaining.py
# 3. The program asks for 3 things, in this order:
#       FACTS  ->  RULES  ->  QUERY
#
# NAMING RULES
#   * Constants  start with a CAPITAL letter : Robert, T1, A, America
#   * Variables  start with a small letter   : x, y, p, q, r
#   * Predicates look like  Name(arg1,arg2)   e.g. Owns(A,T1)
#
# HOW TO TYPE EACH INPUT
#   FACTS : type the count, then one fact per line (constants only)
#   RULES : type the count, then one rule per line in the form
#               Premise1 & Premise2 -> Conclusion
#           ( & means AND,  -> means THEN,  one premise = no & )
#   QUERY : the single fact you want proved
#
# SAMPLE INPUT  (type exactly these lines, one per line)
#   4
#   American(Robert)
#   Missile(T1)
#   Owns(A,T1)
#   Enemy(A,America)
#   4
#   Missile(x) -> Weapons(x)
#   Missile(x) & Owns(A,x) -> Sells(Robert,x,A)
#   Enemy(x,America) -> Hostile(x)
#   American(p) & Weapons(q) & Sells(p,q,r) & Hostile(r) -> Criminal(p)
#   Criminal(Robert)
#
# SAMPLE OUTPUT (text part, what you see in the terminal)
#   Initial Facts: ['American(Robert)', 'Missile(T1)', 'Owns(A,T1)', 'Enemy(A,America)']
#
#   Applying Backward Chaining...
#
#   ========== QUERY RESULT ==========
#   QUERY PROVED: Criminal(Robert)
#
#   ========== BACKWARD CHAINING PROOF TREE ==========
#   └── Criminal(Robert)
#       [RULE: American(Robert) & Weapons(T1) & Sells(Robert, T1, A) & Hostile(A) -> Criminal(Robert)]
#       [SUBSTITUTION: { p/Robert, q/T1, r/A }]
#       ├── American(Robert)
#       │   [KNOWN FACT]
#       ├── Weapons(T1)
#       │   [RULE: Missile(T1) -> Weapons(T1)]
#       │   [SUBSTITUTION: { x/T1 }]
#       │   └── Missile(T1)
#       │       [KNOWN FACT]
#       ├── Sells(Robert, T1, A)
#       │   [RULE: Missile(T1) & Owns(A, T1) -> Sells(Robert, T1, A)]
#       │   [SUBSTITUTION: { x/T1 }]
#       │   ├── Missile(T1)
#       │   │   [KNOWN FACT]
#       │   └── Owns(A, T1)
#       │       [KNOWN FACT]
#       └── Hostile(A)
#           [RULE: Enemy(A, America) -> Hostile(A)]
#           [SUBSTITUTION: { x/A }]
#           └── Enemy(A, America)
#               [KNOWN FACT]
#   Proof tree image saved as proof_tree.png
#
# PICTURE: a window opens and proof_tree.png is saved. Boxes = goals, an arc
# across lines = ALL those sub-goals must be proved, { } = no substitution,
# { q/T1 } = q replaced by T1; bottom boxes are the known facts.
# ==========================================================

import re
from itertools import count

import matplotlib
import os
if not os.environ.get("DISPLAY") and os.name != "nt":
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import math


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
# 2. CHECK VARIABLES (lowercase = variable, Uppercase = constant)
# ----------------------------------------------------------
def is_variable(x):
    return x[0].islower()


# ----------------------------------------------------------
# 3. APPLY SUBSTITUTIONS
# ----------------------------------------------------------
def apply(x, subs):
    visited = set()
    while x in subs and x not in visited:
        visited.add(x)
        x = subs[x]
    return x


# ----------------------------------------------------------
# 4. SUBSTITUTE IN A WHOLE PREDICATE
# ----------------------------------------------------------
def substitute(s, subs):
    name, args = parse(s)
    args = [apply(x, subs) for x in args]
    return name + "(" + ", ".join(args) + ")"


# ----------------------------------------------------------
# 5. UNIFICATION
# CHANGE: when both sides are variables, the RULE's fresh
# variable is bound to the GOAL's variable (y -> x), so the
# goal keeps its original name (e.g. Weapons(q) -> Missile(q)),
# exactly like the slide.
# ----------------------------------------------------------
def unify(a, b, subs=None):
    subs = {} if subs is None else subs.copy()

    name1, args1 = parse(a)
    name2, args2 = parse(b)

    if name1 != name2 or len(args1) != len(args2):
        return None

    for x, y in zip(args1, args2):
        x = apply(x, subs)
        y = apply(y, subs)

        if x == y:
            continue
        if is_variable(y):
            subs[y] = x
        elif is_variable(x):
            subs[x] = y
        else:
            return None
    return subs


# ----------------------------------------------------------
# 6. STANDARDISE RULE VARIABLES (fresh names per application)
# ----------------------------------------------------------
def standardize_rule(conditions, conclusion, serial):
    variable_map = {}

    def rename_predicate(predicate):
        name, args = parse(predicate)
        new_args = []
        for arg in args:
            if is_variable(arg):
                if arg not in variable_map:
                    variable_map[arg] = arg + "_" + str(serial)
                new_args.append(variable_map[arg])
            else:
                new_args.append(arg)
        return name + "(" + ", ".join(new_args) + ")"

    new_conditions = [rename_predicate(c) for c in conditions]
    new_conclusion = rename_predicate(conclusion)
    return new_conditions, new_conclusion, variable_map


# ----------------------------------------------------------
# NEW: HELPERS FOR DISPLAY
# clean()    : x_3 -> x   (removes the internal _number suffix)
# bindings() : variables that appear in the box and the
#              value they finally got, e.g. {q/T1}
# ----------------------------------------------------------
def clean(text):
    return re.sub(r'_\d+', '', text)


def bindings(shown_goal, final_subs):
    _, args = parse(shown_goal)
    result = {}
    for a in args:
        if is_variable(a):
            value = apply(a, final_subs)
            if value != a:
                result[clean(a)] = clean(value)
    return result


# ----------------------------------------------------------
# 7. PROVE ALL PREMISES OF A RULE
# ----------------------------------------------------------
def prove_sequence(goals, facts, rules, subs, active, depth, serial):
    if not goals:
        return subs, []

    result = prove_goal(goals[0], facts, rules, subs, active,
                        depth + 1, serial)
    if result is None:
        return None

    new_subs, proof = result

    remaining = prove_sequence(goals[1:], facts, rules, new_subs,
                               active, depth, serial)
    if remaining is None:
        return None

    final_subs, remaining_proofs = remaining
    return final_subs, [proof] + remaining_proofs


# ----------------------------------------------------------
# 8. BACKWARD CHAINING
# CHANGE: every proof node now stores
#   "shown"  : the goal as it looked when it was attempted
#              (e.g. Sells(Robert, T1, r))
#   "binds"  : substitution produced while proving it ({r/A})
# ----------------------------------------------------------
def prove_goal(goal, facts, rules, subs=None, active=None,
               depth=0, serial=None):

    if subs is None:
        subs = {}
    if active is None:
        active = set()
    if serial is None:
        serial = count(1)

    if depth > 50:
        return None

    goal = substitute(goal, subs)
    shown = goal                      # goal as displayed in the box

    if goal in active:
        return None

    new_active = active | {goal}

    # FIRST: known facts
    for fact in facts:
        new_subs = unify(goal, fact, subs)
        if new_subs is not None:
            proof = {
                "goal": substitute(goal, new_subs),
                "shown": clean(shown),
                "binds": bindings(shown, new_subs),
                "rule": None,
                "substitutions": {},
                "children": []
            }
            return new_subs, proof

    # SECOND: rules
    for conditions, conclusion in rules:
        current_serial = next(serial)

        fresh_conditions, fresh_conclusion, variable_map = (
            standardize_rule(conditions, conclusion, current_serial))

        new_subs = unify(goal, fresh_conclusion, subs)
        if new_subs is None:
            continue

        result = prove_sequence(fresh_conditions, facts, rules,
                                new_subs, new_active, depth, serial)
        if result is None:
            continue

        final_subs, children = result

        display_subs = {}
        for original, fresh in variable_map.items():
            value = apply(fresh, final_subs)
            if value != fresh:
                display_subs[original] = value

        readable_conditions = [substitute(c, final_subs)
                               for c in fresh_conditions]
        readable_conclusion = substitute(fresh_conclusion, final_subs)

        proof = {
            "goal": substitute(goal, final_subs),
            "shown": clean(shown),
            "binds": bindings(shown, final_subs),
            "rule": " & ".join(readable_conditions) + " -> "
                    + readable_conclusion,
            "substitutions": display_subs,
            "children": children
        }
        return final_subs, proof

    return None


# ----------------------------------------------------------
# 9. TEXT HELPERS
# ----------------------------------------------------------
def display_substitutions(subs):
    if not subs:
        return "{}"
    return "{ " + ", ".join(k + "/" + v for k, v in subs.items()) + " }"


def display_tree(node, prefix="", is_last=True):
    connector = "└── " if is_last else "├── "
    print(prefix + connector + node["goal"])
    new_prefix = prefix + ("    " if is_last else "│   ")

    if node["rule"] is None:
        print(new_prefix + "[KNOWN FACT]")
        return

    print(new_prefix + "[RULE: " + node["rule"] + "]")
    print(new_prefix + "[SUBSTITUTION: "
          + display_substitutions(node["substitutions"]) + "]")

    children = node["children"]
    for i, child in enumerate(children):
        display_tree(child, new_prefix, i == len(children) - 1)


# ----------------------------------------------------------
# 10. NEW: PPT-STYLE DRAWING
# Boxes for goals, lines to sub-goals, an arc joining the
# lines when ALL children must be proved (AND), and the
# substitution { } written below every box.
# ----------------------------------------------------------
def assign_positions(node, depth=0, leaf_counter=None):
    """x = centre over children, y = depth. Leaves get 1 slot each."""
    if leaf_counter is None:
        leaf_counter = [0]

    node["depth"] = depth

    if not node["children"]:
        node["x"] = leaf_counter[0]
        leaf_counter[0] += 1
    else:
        for child in node["children"]:
            assign_positions(child, depth + 1, leaf_counter)
        xs = [c["x"] for c in node["children"]]
        node["x"] = (min(xs) + max(xs)) / 2
    return leaf_counter[0]


def max_depth(node):
    return max([node["depth"]] +
               [max_depth(c) for c in node["children"]])


def draw_node(ax, node, x_gap, y_gap):
    x = node["x"] * x_gap
    y = -node["depth"] * y_gap

    # --- lines to children + AND arc ---
    kids = node["children"]
    if kids:
        start_y = y - 1.0
        for c in kids:
            cx, cy = c["x"] * x_gap, -c["depth"] * y_gap
            ax.plot([x, cx], [start_y, cy + 0.32], color="black",
                    lw=1.3, zorder=1)

        if len(kids) > 1:
            angles = [math.degrees(math.atan2(
                          -c["depth"] * y_gap + 0.32 - start_y,
                          c["x"] * x_gap - x)) % 360 for c in kids]
            ax.add_patch(Arc((x, start_y), 1.5, 1.2,
                             theta1=min(angles), theta2=max(angles),
                             color="black", lw=1.3, zorder=2))

    # --- box ---
    ax.text(x, y, node["shown"], ha="center", va="center",
            fontsize=10, zorder=3,
            bbox=dict(boxstyle="square,pad=0.5", fc="white",
                      ec="black", lw=1.5))

    # --- substitution below the box ---
    ax.text(x, y - 0.62, display_substitutions(node["binds"]),
            ha="center", va="center", fontsize=9, color="navy",
            zorder=4, bbox=dict(fc="white", ec="none", pad=1))

    for c in kids:
        draw_node(ax, c, x_gap, y_gap)


def draw_tree(proof, filename="proof_tree.png"):
    n_leaves = assign_positions(proof)
    levels = max_depth(proof) + 1

    x_gap, y_gap = 3.0, 2.2
    fig, ax = plt.subplots(figsize=(max(8, n_leaves * 3), levels * 2.4))

    draw_node(ax, proof, x_gap, y_gap)

    ax.set_xlim(-1.8, (n_leaves - 1) * x_gap + 1.8)
    ax.set_ylim(-(levels - 1) * y_gap - 1.2, 1)
    ax.axis("off")
    ax.set_title("Backward Chaining Proof Tree", fontsize=13)

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    print("Proof tree image saved as", filename)
    plt.show()


# ----------------------------------------------------------
# 11. MAIN PROGRAM
# ----------------------------------------------------------
def main():

    # ======================================================
    # HOW TO RUN
    #   python backward_chaining.py
    # The program asks 3 things, in this order:
    #   1) FACTS   2) RULES   3) QUERY
    # ======================================================
    # NAMING RULES (very important)
    #   * Constants  -> start with a CAPITAL letter : Robert, T1, A, America
    #   * Variables  -> start with a small letter   : x, y, p, q, r
    #   * Predicates are written like  Name(arg1, arg2)
    #   * No spaces are needed inside brackets, e.g. Owns(A,T1)
    # ======================================================

    print("\nBACKWARD REASONING IN FIRST ORDER LOGIC")
    print("---------------------------------------")

    # ---------------- INPUT 1: FACTS ----------------
    # First type HOW MANY facts you have, press Enter,
    # then type each fact on its own line.
    #
    #   Enter number of facts: 4
    #   Enter fact: American(Robert)
    #   Enter fact: Missile(T1)
    #   Enter fact: Owns(A,T1)
    #   Enter fact: Enemy(A,America)
    #
    # Facts contain ONLY constants (capital letters), no variables.
    facts = []

    n = int(input("\nEnter number of facts: "))

    for i in range(n):
        fact = input("Enter fact: ").strip()
        parse(fact)                  # stops with an error if format is wrong
        facts.append(fact)

    # ---------------- INPUT 2: RULES ----------------
    # First type HOW MANY rules, then each rule on its own line.
    # Format:   Premise1 & Premise2 -> Conclusion
    #   * use  &   between premises (means AND)
    #   * use  ->  before the conclusion (means "then")
    #   * a rule with one premise has no &
    #   * use small letters for variables so they can match any constant
    #
    #   Enter number of rules: 4
    #   Missile(x) -> Weapons(x)
    #   Missile(x) & Owns(A,x) -> Sells(Robert,x,A)
    #   Enemy(x,America) -> Hostile(x)
    #   American(p) & Weapons(q) & Sells(p,q,r) & Hostile(r) -> Criminal(p)
    rules = []

    r = int(input("\nEnter number of rules: "))

    for i in range(r):
        rule = input("Enter rule (A(x) & B(x) -> C(x)): ").strip()

        if rule.count("->") != 1:
            raise ValueError("Invalid rule format")

        left, right = rule.split("->")

        conditions = [x.strip() for x in left.split("&")]
        conclusion = right.strip()

        for condition in conditions:
            parse(condition)
        parse(conclusion)

        rules.append((conditions, conclusion))

    # ---------------- INPUT 3: QUERY ----------------
    # The single fact you want the program to prove.
    #   Enter query: Criminal(Robert)
    query = input("\nEnter query: ").strip()

    parse(query)

    # ---------------- RUN BACKWARD CHAINING ----------------
    print("\nInitial Facts:", facts)

    print("\nApplying Backward Chaining...")

    result = prove_goal(query, facts, rules)

    # OUTPUT 1: QUERY RESULT
    #   QUERY PROVED     -> the query can be proved, tree shown below
    #   QUERY NOT PROVED -> not provable from the given facts and rules
    print("\n========== QUERY RESULT ==========")

    if result is not None:
        final_subs, proof = result
        print("QUERY PROVED:", query)

        # OUTPUT 2: TEXT PROOF TREE
        #   Top line = the query. Lines indented under a goal are the
        #   sub-goals needed to prove it.
        #   [KNOWN FACT]    -> goal is directly in your fact list
        #   [RULE: ...]     -> rule used, with values filled in
        #   [SUBSTITUTION]  -> variable values used, e.g. { p/Robert }
        print("\n========== BACKWARD CHAINING PROOF TREE ==========")
        display_tree(proof)

        # OUTPUT 3: PICTURE OF THE TREE (opens in a window + saved as
        #   proof_tree.png in the same folder)
        #   Box          : a goal / sub-goal (query on top)
        #   Arc across   : ALL the sub-goals joined by it must be proved (AND)
        #   { }          : empty substitution (nothing was replaced)
        #   { q/T1 }     : variable q was replaced by constant T1
        #   Bottom boxes : known facts (the leaves of the tree)
        draw_tree(proof)
    else:
        print("QUERY NOT PROVED:", query)


if __name__ == "__main__":
    main()
