import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1
# 2. Use ** for powers.
# 3. Enter lower and upper limits.
# 4. Enter number of wolves (at least 3) and iterations.
# 5. This implementation minimizes the expression.

expr = input("Enter objective function: ")
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of wolves: "))
iterations = int(input("Enter iterations: "))

def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})

wolves = [random.uniform(low, high) for _ in range(n)]

for t in range(iterations):

    wolves.sort(key=fitness)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - 2 * t / iterations

    old = wolves.copy()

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
    best = min(wolves, key=fitness)

    print("Iteration:", t+1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))

# Final result
best = min(wolves, key=fitness)

print("\nBest solution:", best)
print("Minimum fitness:", fitness(best))