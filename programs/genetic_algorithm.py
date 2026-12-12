import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, x**2 + 2*x + 1, x**3 - 4*x + 5
# 2. Use ** for powers, NOT ^.
# 3. Use * for multiplication.
# 4. You can use math functions: sqrt(x), sin(x), cos(x), exp(x), log(x).
# 5. Enter MIN to minimize or MAX to maximize.
# 6. Enter the lower and upper limits of x.
# 7. Enter population size (at least 2) and generations.
# 8. Enter mutation rate between 0 and 1.
#    Example: 0.2 means 20% mutation probability.

expr = input("Enter fitness expression: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter population size: "))
gen = int(input("Enter generations: "))
mutation_rate = float(input("Enter mutation rate (0 to 1): "))


def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})


def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)


# Initialize population randomly
population = [random.uniform(low, high) for _ in range(n)]

for i in range(gen):

    # Selection
    population.sort(key=score, reverse=True)

    # Elitism
    new_population = [population[0]]

    while len(new_population) < n:

        # Select two parents
        p1, p2 = random.sample(population[:max(2, n//2)], 2)

        # Crossover
        child = (p1 + p2) / 2

        # Mutation
        if random.random() < mutation_rate:
            child += random.uniform(-1, 1)

        # Keep child within limits
        child = max(low, min(high, child))

        new_population.append(child)

    # Update population
    population = new_population

    # Display generation results
    best = max(population, key=score)

    print("Generation:", i + 1,
          "| Best solution:", best,
          "| Fitness:", fitness(best))


# Final result
best = max(population, key=score)

print("\nBest solution:", best)
print("Fitness value:", fitness(best))