import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, -(x-3)**2 + 10
# 2. Use ** for powers.
# 3. Enter MIN to minimize or MAX to maximize.
# 4. Enter lower and upper limits.
# 5. Enter number of cells and iterations.
# 6. Each cell interacts with its left and right neighbours.

expr = input("Enter objective function: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of cells: "))
iterations = int(input("Enter iterations: "))


def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})


# Convert MIN/MAX into a common maximization score
def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)


# Initialize cells
cells = [random.uniform(low, high) for _ in range(n)]

for i in range(iterations):

    old = cells.copy()
    new = cells.copy()

    step = 2 * (1 - i / iterations)

    for j in range(n):

        left = (j - 1) % n
        right = (j + 1) % n

        # Select best among cell and neighbours
        best = max(
            [old[j], old[left], old[right]],
            key=score
        )

        candidate = best + random.uniform(-step, step)
        candidate = max(low, min(high, candidate))

        if score(candidate) > score(old[j]):
            new[j] = candidate

    cells = new.copy()

    # Display iteration results
    best = max(cells, key=score)

    print("Iteration:", i+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))


# Final result
best = max(cells, key=score)

print("\nBest solution:", best)
print("Best fitness:", fitness(best))
