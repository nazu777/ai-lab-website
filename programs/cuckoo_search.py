import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1
# 2. Use ** for powers.
# 3. Enter lower and upper limits.
# 4. Enter number of nests and iterations.
# 5. This implementation minimizes the expression.

expr = input("Enter objective function: ")
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of nests: "))
iterations = int(input("Enter iterations: "))

def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})

def levy():
    beta = 1.5
    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (math.gamma((1 + beta) / 2) * beta *
           2 ** ((beta - 1) / 2))
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / abs(v) ** (1 / beta)

nests = [random.uniform(low, high) for _ in range(n)]
pa = 0.25

for it in range(iterations):

    best = min(nests, key=fitness)

    for i in range(n):
        new = nests[i] + 0.1 * levy() * (nests[i] - best)
        new = max(low, min(high, new))

        j = random.randrange(n)

        if fitness(new) < fitness(nests[j]):
            nests[j] = new

    nests.sort(key=fitness)

    for i in range(int(pa * n)):
        nests[-(i+1)] = random.uniform(low, high)

    # Display iteration results
    best = min(nests, key=fitness)
    print("Iteration:", it+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))

# Final result
best = min(nests, key=fitness)

print("\nBest solution:", best)
print("Minimum fitness:", fitness(best))