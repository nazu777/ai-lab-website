import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter the target mathematical expression using x.
#    Example: x**2 + 2*x + 1
# 2. Use ** for powers and * for multiplication.
# 3. Enter x values separated by spaces.
#    Example: 1 2 3 4
# 4. Enter MAX to maximize fitness or MIN to minimize fitness.
# 5. Enter the number of generations.
# 6. The algorithm searches for coefficients a, b and c
#    in the expression: y = a*x**2 + b*x + c.

expr = input("Enter target expression: ")
mode = input("Enter MIN or MAX: ").upper()

x_values = list(map(float, input(
    "Enter x values separated by spaces: ").split()))

generations = int(input("Enter number of generations: "))

y_values = [
    eval(expr, {"__builtins__": {}},
         {"x": x, **vars(math)})
    for x in x_values
]

def fitness(chromosome):
    a, b, c = chromosome

    error = sum(
        (a*x*x + b*x + c - y)**2
        for x, y in zip(x_values, y_values)
    )

    return 1 / (1 + error)


def score(chromosome):
    return fitness(chromosome) if mode == "MAX" else -fitness(chromosome)


population = [
    [random.uniform(-5, 5) for _ in range(3)]
    for _ in range(10)
]

mutation_rate = 0.2

for g in range(generations):

    population.sort(key=score, reverse=True)

    new_population = [population[0].copy()]

    while len(new_population) < 10:

        p1, p2 = random.sample(population[:5], 2)

        child = [p1[0], p2[1], p1[2]]

        if random.random() < mutation_rate:
            j = random.randrange(3)
            child[j] += random.uniform(-1, 1)

        new_population.append(child)

    population = new_population

    # Display every generation
    best = max(population, key=score)

    print("Generation:", g+1,
          "| Best chromosome:", best,
          "| Fitness:", fitness(best))

# Final result
best = max(population, key=score)

print("\nBest coefficients:", best)
print("Fitness:", fitness(best))

a, b, c = best
print("Expression:", a, "* x^2 +", b, "* x +", c)
