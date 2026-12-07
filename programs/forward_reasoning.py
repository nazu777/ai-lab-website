# ==========================================================
# FORWARD REASONING IN FIRST ORDER LOGIC (PPT-STYLE INFERENCE GRAPH)
# ----------------------------------------------------------
# HOW TO USE (read this first)
# ----------------------------------------------------------
# 1. Install the drawing library once:   pip install matplotlib
# 2. Run:                                python forward_chaining.py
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
#   Applying Forward Chaining...
#
#   Derived: Weapons(T1)
#   Derived: Sells(Robert, T1, A)
#   Derived: Hostile(A)
#   Derived: Criminal(Robert)
#
#   ========== FINAL KNOWLEDGE BASE ==========
#   American(Robert)
#   Missile(T1)
#   Owns(A,T1)
#   Enemy(A,America)
#   Weapons(T1)
#   Sells(Robert, T1, A)
#   Hostile(A)
#   Criminal(Robert)
#
#   ========== QUERY RESULT ==========
#   QUERY PROVED: Criminal(Robert)
#
#   ========== PROOF TREE ==========
#   └── Criminal(Robert)
#       ├── American(Robert)
#       ├── Weapons(T1)
#       │   └── Missile(T1)
#       ├── Sells(Robert, T1, A)
#       │   ├── Missile(T1)
#       │   └── Owns(A,T1)
#       └── Hostile(A)
#           └── Enemy(A,America)
#   Inference graph saved as inference_graph.png
#
# PICTURE: a window opens and inference_graph.png is saved. Top row =
# initial facts, middle row = derived facts, bottom = Criminal(Robert); blue
# arrows mean 'used to derive'; the rule used is written beside the
# conclusion.
# ==========================================================

import re
import os

import matplotlib
if not os.environ.get("DISPLAY") and os.name != "nt":
    matplotlib.use("Agg")          # no window available (server)
import matplotlib.pyplot as plt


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
# 2. CHECK VARIABLES (lowercase = variable)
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
# ----------------------------------------------------------
def match_conditions(conditions, facts):
    results = [({}, [])]

    for condition in conditions:
        new_results = []
        for sub, matched_facts in results:
            for fact in facts:
                new_sub = unify(condition, fact, sub.copy())
                if new_sub is not None:
                    new_results.append((new_sub, matched_facts + [fact]))
        results = new_results
        if not results:
            break
    return results


# ----------------------------------------------------------
# 7. FORWARD CHAINING
# CHANGE: also remembers WHICH RULE produced each fact
# (needed for the rule text shown beside the graph).
# ----------------------------------------------------------
def forward_chain(facts, rules):

    facts = list(dict.fromkeys(facts))
    initial_facts = facts.copy()

    derivations = {}     # derived fact -> facts that produced it
    rule_used = {}       # derived fact -> rule text

    changed = True
    while changed:
        changed = False
        for conditions, conclusion in rules:
            for sub, matched_facts in match_conditions(conditions, facts):

                new_fact = substitute(conclusion, sub)

                if new_fact not in facts:
                    facts.append(new_fact)
                    derivations[new_fact] = matched_facts
                    rule_used[new_fact] = (
                        " ∧ ".join(conditions) + " ⇒ " + conclusion)

                    print("Derived:", new_fact)
                    changed = True

    return initial_facts, facts, derivations, rule_used


# ----------------------------------------------------------
# 8. NEW: LEVELS AND RELEVANT FACTS
# level 0       : initial facts
# level n (n>0) : 1 + highest level among its premises
# Only facts that actually lead to the query are drawn,
# exactly like the slide.
# ----------------------------------------------------------
def get_level(fact, derivations, memo):
    if fact in memo:
        return memo[fact]
    if fact not in derivations:
        memo[fact] = 0
    else:
        memo[fact] = 1 + max(get_level(p, derivations, memo)
                             for p in derivations[fact])
    return memo[fact]


def relevant_facts(query, derivations):
    needed, stack = set(), [query]
    while stack:
        f = stack.pop()
        if f in needed:
            continue
        needed.add(f)
        stack.extend(derivations.get(f, []))
    return needed


# ----------------------------------------------------------
# 9. NEW: PPT-STYLE INFERENCE GRAPH
# ----------------------------------------------------------
def draw_graph(initial_facts, derivations, rule_used, query,
               filename="inference_graph.png"):

    needed = relevant_facts(query, derivations)

    # ---- group facts by level (keep input order on level 0) ----
    memo = {}
    levels = {}
    ordered = [f for f in initial_facts if f in needed] + \
              [f for f in derivations if f in needed]

    for f in ordered:
        levels.setdefault(get_level(f, derivations, memo), []).append(f)

    x_gap, y_gap = 3.6, 3.0
    pos = {}

    # level 0: evenly spaced
    for i, f in enumerate(levels[0]):
        pos[f] = (i * x_gap, 0)

    # higher levels: centre under the average x of their premises
    for lvl in sorted(k for k in levels if k > 0):
        row = sorted(levels[lvl],
                     key=lambda f: sum(pos[p][0] for p in derivations[f])
                                   / len(derivations[f]))
        last_x = None
        for f in row:
            x = sum(pos[p][0] for p in derivations[f]) / len(derivations[f])
            if last_x is not None and x < last_x + x_gap:
                x = last_x + x_gap          # avoid overlapping boxes
            pos[f] = (x, -lvl * y_gap)
            last_x = x

    xs = [p[0] for p in pos.values()]
    n_levels = max(levels) + 1

    fig, ax = plt.subplots(figsize=(max(9, (max(xs) - min(xs)) * 0.75 + 5),
                                    n_levels * 2.4 + 1))

    # ---- arrows (premise -> conclusion) ----
    # Several arrows into one box are spread along its top edge
    # so their heads do not pile up on a single point.
    for child, parents in derivations.items():
        if child not in pos:
            continue
        cx, cy = pos[child]
        plist = sorted(dict.fromkeys(parents), key=lambda p: pos[p][0])
        k = len(plist)
        for i, p in enumerate(plist):
            px, py = pos[p]
            end_x = cx + (0 if k == 1 else (i - (k - 1) / 2) * 0.55)
            ax.annotate("", xy=(end_x, cy + 0.45), xytext=(px, py - 0.45),
                        arrowprops=dict(arrowstyle="-|>", color="blue",
                                        lw=1.8, shrinkA=0, shrinkB=0),
                        zorder=1)

    # ---- boxes ----
    for f, (x, y) in pos.items():
        ax.text(x, y, f.replace(",", ", ").replace(",  ", ", "),
                ha="center", va="center", fontsize=12, zorder=3,
                bbox=dict(boxstyle="square,pad=0.6", fc="white",
                          ec="black", lw=1.8))

    # ---- rule text beside the final conclusion ----
    qx, qy = pos[query]
    ax.text(qx + 2.2, qy + 0.3, rule_used[query], ha="left", va="center",
            fontsize=11, color="black")

    ax.set_xlim(min(xs) - 2.2, max(max(xs), qx) + 9)
    ax.set_ylim(-(n_levels - 1) * y_gap - 1.2, 1.2)
    ax.axis("off")
    ax.set_title("Forward Chaining Proof", fontsize=14)

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    print("Inference graph saved as", filename)
    plt.show()


# ----------------------------------------------------------
# 10. TEXT PROOF TREE (kept from your original program)
# ----------------------------------------------------------
def show_tree(fact, derivations, prefix="", is_last=True):
    print(prefix + ("└── " if is_last else "├── ") + fact)
    parents = derivations.get(fact, [])
    for i, parent in enumerate(parents):
        show_tree(parent, derivations,
                  prefix + ("    " if is_last else "│   "),
                  i == len(parents) - 1)


# ----------------------------------------------------------
# 11. MAIN PROGRAM
# ----------------------------------------------------------
def main():

    # ======================================================
    # HOW TO RUN
    #   python forward_chaining.py
    # The program asks 3 things, in this order:
    #   1) FACTS   2) RULES   3) QUERY
    # ======================================================
    # NAMING RULES (very important)
    #   * Constants  -> start with a CAPITAL letter : Robert, T1, A, America
    #   * Variables  -> start with a small letter   : x, y, p, q, r
    #   * Predicates are written like  Name(arg1, arg2)
    #   * No spaces are needed inside brackets, e.g. Owns(A,T1)
    # ======================================================

    print("\nFORWARD REASONING IN FIRST ORDER LOGIC")
    print("--------------------------------------")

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

        # Split the premises on '&'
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

    # ---------------- RUN FORWARD CHAINING ----------------
    print("\nInitial Facts:", facts)

    print("\nApplying Forward Chaining...\n")

    # OUTPUT 1 (printed live while it runs):
    #   "Derived: Weapons(T1)"  etc.
    #   Each line is a NEW fact created by applying a rule.
    #   They appear in the order the rules fired.
    initial_facts, final_facts, derivations, rule_used = forward_chain(
        facts, rules)

    # OUTPUT 2: FINAL KNOWLEDGE BASE
    #   Your original facts first, then every derived fact.
    print("\n========== FINAL KNOWLEDGE BASE ==========")
    for fact in final_facts:
        print(fact)

    # Check whether the query matches any fact in the knowledge base
    proved_fact = None
    for fact in final_facts:
        if unify(query, fact) is not None:
            proved_fact = fact
            break

    # OUTPUT 3: QUERY RESULT
    #   QUERY PROVED     -> the query was derived, proof is shown below
    #   QUERY NOT PROVED -> not derivable from the given facts and rules
    print("\n========== QUERY RESULT ==========")

    if proved_fact is not None:
        print("QUERY PROVED:", query)

        # OUTPUT 4: TEXT PROOF TREE
        #   Read it top-down: the top line is the query; the lines
        #   indented under a fact are the facts that PRODUCED it.
        #   Lines with nothing under them are the initial facts.
        print("\n========== PROOF TREE ==========")
        show_tree(proved_fact, derivations)

        # OUTPUT 5: INFERENCE GRAPH (opens in a window + saved as
        #   inference_graph.png in the same folder)
        #   Top row   : initial facts (level 0)
        #   Middle row: facts derived from them (level 1)
        #   Bottom    : the query (final conclusion)
        #   Blue arrow: "this fact was used to derive that fact"
        #   Text at the side: the rule used for the final conclusion
        draw_graph(initial_facts, derivations, rule_used, proved_fact)
    else:
        print("QUERY NOT PROVED:", query)


if __name__ == "__main__":
    main()
