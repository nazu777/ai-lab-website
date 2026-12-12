import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1
# 2. Use ** for powers.
# 3. Enter MIN to minimize or MAX to maximize.
# 4. Enter lower and upper limits.
# 5. Enter number of nests and iterations.

expr = input("Enter objective function: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of nests: "))
iterations = int(input("Enter iterations: "))


def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})


# Convert MIN/MAX into a common maximization score
def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)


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


# Initialize nests
nests = [random.uniform(low, high) for _ in range(n)]
pa = 0.25

for it in range(iterations):

    best = max(nests, key=score)

    for i in range(n):
        new = nests[i] + 0.1 * levy()
        new = max(low, min(high, new))

        j = random.randrange(n)

        if score(new) > score(nests[j]):
            nests[j] = new

    # Sort nests according to MIN/MAX
    nests.sort(key=score, reverse=True)

    # Abandon worst nests
    for i in range(int(pa * n)):
        nests[-(i+1)] = random.uniform(low, high)

    # Display iteration results
    best = max(nests, key=score)

    print("Iteration:", it+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))


# Final result
best = max(nests, key=score)

print("\nBest solution:", best)
print("Best fitness:", fitness(best))
