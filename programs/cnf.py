# ==========================================================
# PROGRAM 10: CONVERT FIRST ORDER LOGIC INTO CNF
# ==========================================================
# INPUT EXAMPLE:
# forall x (P(x) -> exists y Q(x,y))
#
# Operators:
# ~ = NOT, & = AND, | = OR
# -> = IMPLIES, <-> = BICONDITIONAL
#
# Quantifiers:
# forall x = Universal
# exists x = Existential

import re

# ----------------------------------------------------------
# 1. TOKENIZATION
# Separates the input into logical symbols and identifiers.
# ----------------------------------------------------------

def tokenize(s):
    pattern = r'<->|->|[A-Za-z_]\w*|[()&,|~]'
    tokens = re.findall(pattern, s)

    # Ensure that no invalid characters were silently ignored
    if ''.join(tokens) != re.sub(r'\s+', '', s):
        raise ValueError("Invalid characters in expression")

    return tokens


# ----------------------------------------------------------
# 2. PARSING
# Converts the input into a syntax tree.
# ----------------------------------------------------------

class Parser:

    def __init__(self, tokens):
        self.t = tokens
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self):
        token = self.peek()
        if token is None:
            raise ValueError("Unexpected end of expression")
        self.i += 1
        return token

    def expect(self, token):
        if self.take() != token:
            raise ValueError("Expected " + token)

    # Parse terms: x, John, Father(x), etc.
    def term(self):
        name = self.take()

        if not name[0].isalpha() and name[0] != '_':
            raise ValueError("Invalid term")

        if self.peek() == '(':
            self.take()
            args = [self.term()]

            while self.peek() == ',':
                self.take()
                args.append(self.term())

            self.expect(')')
            return ('func', name, args)

        if name[0].islower():
            return ('var', name)

        return ('const', name)

    # Parse atomic predicates
    def atom(self):
        name = self.take()
        args = []

        if self.peek() == '(':
            self.take()
            args.append(self.term())

            while self.peek() == ',':
                self.take()
                args.append(self.term())

            self.expect(')')

        return ('atom', name, args)

    # Highest precedence: NOT and quantifiers
    def unary(self):

        if self.peek() == '~':
            self.take()
            return ('not', self.unary())

        if self.peek() in ('forall', 'exists'):
            q = self.take()
            var = self.take()
            return (q, var, self.unary())

        if self.peek() == '(':
            self.take()
            e = self.iff()
            self.expect(')')
            return e

        return self.atom()

    # AND
    def conjunction(self):
        left = self.unary()

        while self.peek() == '&':
            self.take()
            left = ('and', left, self.unary())

        return left

    # OR
    def disjunction(self):
        left = self.conjunction()

        while self.peek() == '|':
            self.take()
            left = ('or', left, self.conjunction())

        return left

    # Implication (right associative)
    def implication(self):
        left = self.disjunction()

        if self.peek() == '->':
            self.take()
            return ('implies', left, self.implication())

        return left

    # Biconditional
    def iff(self):
        left = self.implication()

        while self.peek() == '<->':
            self.take()
            left = ('iff', left, self.implication())

        return left

    def parse(self):
        result = self.iff()

        if self.peek() is not None:
            raise ValueError("Unexpected token: " + self.peek())

        return result


# ----------------------------------------------------------
# 3. DISPLAY EXPRESSION
# Converts the syntax tree back into readable logic.
# ----------------------------------------------------------

def show(e):

    op = e[0]

    if op == 'atom':
        args = ','.join(show_term(a) for a in e[2])
        return e[1] + ('(' + args + ')' if e[2] else '')

    if op in ('var', 'const'):
        return e[1]

    if op == 'func':
        return e[1] + '(' + ','.join(show_term(a) for a in e[2]) + ')'

    if op == 'not':
        return '~' + show(e[1])

    if op in ('forall', 'exists'):
        return op + ' ' + e[1] + ' (' + show(e[2]) + ')'

    symbol = {'and': '&', 'or': '|',
              'implies': '->', 'iff': '<->'}

    return '(' + show(e[1]) + ' ' + symbol[op] + ' ' + show(e[2]) + ')'


def show_term(t):
    if t[0] in ('var', 'const'):
        return t[1]

    return t[1] + '(' + ','.join(show_term(a) for a in t[2]) + ')'


# ----------------------------------------------------------
# 4. ELIMINATE IMPLICATION AND BICONDITIONAL
# P -> Q becomes ~P | Q
# P <-> Q becomes (~P | Q) & (~Q | P)
# ----------------------------------------------------------

def eliminate(e):

    op = e[0]

    if op in ('atom',):
        return e

    if op == 'not':
        return ('not', eliminate(e[1]))

    if op in ('forall', 'exists'):
        return (op, e[1], eliminate(e[2]))

    a = eliminate(e[1])
    b = eliminate(e[2])

    if op == 'implies':
        return ('or', ('not', a), b)

    if op == 'iff':
        return ('and',
                ('or', ('not', a), b),
                ('or', ('not', b), a))

    return (op, a, b)


# ----------------------------------------------------------
# 5. CONVERT TO NEGATION NORMAL FORM (NNF)
# Pushes NOT inside and changes quantifiers when needed.
# ----------------------------------------------------------

def nnf(e, neg=False):

    op = e[0]

    if op == 'atom':
        return ('not', e) if neg else e

    if op == 'not':
        return nnf(e[1], not neg)

    if op in ('forall', 'exists'):
        q = op

        if neg:
            q = 'exists' if op == 'forall' else 'forall'

        return (q, e[1], nnf(e[2], neg))

    if neg:
        op = 'or' if op == 'and' else 'and'

    return (op, nnf(e[1], neg), nnf(e[2], neg))


# ----------------------------------------------------------
# 6. STANDARDISE VARIABLES APART
# Renames bound variables to avoid naming conflicts.
# ----------------------------------------------------------

def standardise(e, env=None, count=None):

    if env is None:
        env = {}

    if count is None:
        count = [0]

    op = e[0]

    if op == 'atom':
        return ('atom', e[1], [rename_term(a, env) for a in e[2]])

    if op == 'not':
        return ('not', standardise(e[1], env, count))

    if op in ('forall', 'exists'):
        count[0] += 1
        new = e[1] + '_' + str(count[0])

        new_env = env.copy()
        new_env[e[1]] = new

        return (op, new, standardise(e[2], new_env, count))

    return (op, standardise(e[1], env, count),
            standardise(e[2], env, count))


def rename_term(t, env):

    if t[0] == 'var':
        return ('var', env.get(t[1], t[1]))

    if t[0] == 'func':
        return ('func', t[1], [rename_term(a, env) for a in t[2]])

    return t


# ----------------------------------------------------------
# 7. SKOLEMISATION
# Existential variables become Skolem constants/functions.
# ----------------------------------------------------------

def substitute(e, var, value):

    op = e[0]

    if op == 'atom':
        return ('atom', e[1], [replace_term(a, var, value) for a in e[2]])

    if op == 'not':
        return ('not', substitute(e[1], var, value))

    if op in ('and', 'or'):
        return (op, substitute(e[1], var, value),
                substitute(e[2], var, value))

    return e


def replace_term(t, var, value):

    if t == ('var', var):
        return value

    if t[0] == 'func':
        return ('func', t[1], [replace_term(a, var, value) for a in t[2]])

    return t


def skolem(e, universals=None, counter=None):

    if universals is None:
        universals = []

    if counter is None:
        counter = [0]

    op = e[0]

    if op == 'forall':
        return skolem(e[2], universals + [e[1]], counter)

    if op == 'exists':
        counter[0] += 1
        name = 'sk' + str(counter[0])

        if universals:
            value = ('func', name, [('var', v) for v in universals])
        else:
            value = ('const', name)

        e = substitute(e[2], e[1], value)
        return skolem(e, universals, counter)

    if op in ('and', 'or'):
        return (op, skolem(e[1], universals, counter),
                skolem(e[2], universals, counter))

    return e


# ----------------------------------------------------------
# 8. DISTRIBUTION
# Distributes OR over AND to obtain CNF.
# ----------------------------------------------------------

def distribute(a, b):

    if a[0] == 'and':
        return ('and', distribute(a[1], b),
                distribute(a[2], b))

    if b[0] == 'and':
        return ('and', distribute(a, b[1]),
                distribute(a, b[2]))

    return ('or', a, b)


def to_cnf(e):

    if e[0] in ('atom', 'not'):
        return e

    if e[0] == 'and':
        return ('and', to_cnf(e[1]), to_cnf(e[2]))

    return distribute(to_cnf(e[1]), to_cnf(e[2]))


# ----------------------------------------------------------
# 9. MAIN PROGRAM
# Takes input and displays every conversion step.
# ----------------------------------------------------------

def main():

    print("\nFIRST ORDER LOGIC TO CNF CONVERSION")
    print("-----------------------------------")

    print("\nOperators: ~  &  |  ->  <->")
    print("Quantifiers: forall x, exists x")
    print("Use parentheses around compound expressions.")

    s = input("\nEnter FOL expression: ")

    try:

        # Parse input
        e = Parser(tokenize(s)).parse()
        print("\nOriginal Expression:", show(e))

        # Step 1: Remove implications
        e = eliminate(e)
        print("\n1. After implication elimination:", show(e))

        # Step 2: Move negations inward
        e = nnf(e)
        print("\n2. After NNF:", show(e))

        # Step 3: Rename bound variables
        e = standardise(e)
        print("\n3. After standardisation:", show(e))

        # Step 4: Remove existential quantifiers
        e = skolem(e)
        print("\n4. After Skolemisation:", show(e))

        # Step 5: Distribute OR over AND
        e = to_cnf(e)
        print("\n5. FINAL CNF:", show(e))

    except (ValueError, IndexError):
        print("\nInvalid expression! Check the input format.")


if __name__ == "__main__":
    main()
