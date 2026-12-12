import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, -(x-3)**2 + 10
# 2. Use ** for powers.
# 3. Enter MIN to minimize or MAX to maximize.
# 4. Enter lower and upper limits.
# 5. Enter number of wolves (at least 3) and iterations.

expr = input("Enter objective function: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of wolves: "))
iterations = int(input("Enter iterations: "))


def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})


# Convert MIN/MAX into a common maximization score
def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)


# Initialize wolves
wolves = [random.uniform(low, high) for _ in range(n)]

for t in range(iterations):

    # Select Alpha, Beta and Delta
    wolves.sort(key=score, reverse=True)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - 2 * t / iterations

    old = wolves.copy()

    # Update wolf positions
    for i in range(n):
        positions = []

        for leader in [alpha, beta, delta]:
            A = 2 * a * random.random() - a
            C = 2 * random.random()

            D = abs(C * leader - old[i])
            X = leader - A * D

            positions.append(X)

        wolves[i] = sum(positions) / 3
        wolves[i] = max(low, min(high, wolves[i]))

    # Display iteration results
    best = max(wolves, key=score)

    print("Iteration:", t+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))


# Final result
best = max(wolves, key=score)

print("\nBest solution:", best)
print("Best fitness:", fitness(best))
