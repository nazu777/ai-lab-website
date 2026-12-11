import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Example: x**2, x**2 + 2*x + 1
# 2. Use ** for powers.
# 3. Enter lower and upper limits.
# 4. Enter number of particles and iterations.
# 5. This implementation minimizes the expression.

expr = input("Enter objective function: ")
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of particles: "))
iterations = int(input("Enter iterations: "))

def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})

particles = [random.uniform(low, high) for _ in range(n)]
velocity = [0.0] * n

pbest = particles.copy()
gbest = min(pbest, key=fitness)

for _ in range(iterations):
    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        velocity[i] = (
            0.5 * velocity[i]
            + 1.5 * r1 * (pbest[i] - particles[i])
            + 1.5 * r2 * (gbest - particles[i])
        )

        particles[i] += velocity[i]
        particles[i] = max(low, min(high, particles[i]))

        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i]

    gbest = min(pbest, key=fitness)

print("Best solution:", gbest)
print("Minimum fitness:", fitness(gbest))