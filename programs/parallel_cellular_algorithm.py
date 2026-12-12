import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1
# 2. Use ** for powers.
# 3. Enter lower and upper limits.
# 4. Enter number of cells and iterations.
# 5. This implementation minimizes the expression.
# 6. Each cell interacts with its left and right neighbours.

expr = input("Enter objective function: ")
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of cells: "))
iterations = int(input("Enter iterations: "))

def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})

cells = [random.uniform(low, high) for _ in range(n)]

for i in range(iterations):

    old = cells.copy()
    new = cells.copy()

    step = 2 * (1 - i / iterations)

    for j in range(n):

        left = (j - 1) % n
        right = (j + 1) % n

        best = min(
            [old[j], old[left], old[right]],
            key=fitness
        )

        candidate = best + random.uniform(-step, step)
        candidate = max(low, min(high, candidate))

        if fitness(candidate) < fitness(old[j]):
            new[j] = candidate

    cells = new.copy()

    # Display iteration results
    best = min(cells, key=fitness)

    print("Iteration:", i+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))

# Final result
best = min(cells, key=fitness)

print("\nBest solution:", best)
print("Minimum fitness:", fitness(best))