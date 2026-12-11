import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter the mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1, x**3 - 4*x
# 2. Use ** for powers and * for multiplication.
# 3. Enter MIN to minimize or MAX to maximize.
# 4. Enter lower and upper limits.
# 5. Enter population size and number of generations.

expr = input("Enter fitness expression: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter population size: "))
gen = int(input("Enter generations: "))

def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})

def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)

population = [random.uniform(low, high) for _ in range(n)]

for _ in range(gen):
    population.sort(key=score, reverse=True)

    new_population = [population[0]]

    while len(new_population) < n:
        p1, p2 = random.sample(population[:max(2, n//2)], 2)

        child = (p1 + p2) / 2

        if random.random() < 0.2:
            child += random.uniform(-1, 1)

        child = max(low, min(high, child))
        new_population.append(child)

    population = new_population

best = max(population, key=score)

print("Best solution:", best)
print("Fitness:", fitness(best))