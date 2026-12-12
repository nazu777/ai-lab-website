import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter a mathematical expression using x.
#    Examples: x**2, -(x-3)**2 + 10
# 2. Use ** for powers, NOT ^.
# 3. Use * for multiplication.
# 4. You can use sqrt(x), sin(x), cos(x), exp(x), log(x).
# 5. Enter MIN to minimize or MAX to maximize.
# 6. Enter lower and upper limits.
# 7. Enter number of particles and iterations.

expr = input("Enter objective function: ")
mode = input("Enter MIN or MAX: ").upper()
low = float(input("Enter lower limit: "))
high = float(input("Enter upper limit: "))
n = int(input("Enter number of particles: "))
iterations = int(input("Enter iterations: "))


def fitness(x):
    return eval(expr, {"__builtins__": {}},
                {"x": x, **vars(math)})


# Convert MIN/MAX into a common maximization score
def score(x):
    return fitness(x) if mode == "MAX" else -fitness(x)


# Initialize particles and velocities
particles = [random.uniform(low, high) for _ in range(n)]
velocity = [0.0] * n

pbest = particles.copy()
gbest = max(pbest, key=score)

# PSO parameters
w = 0.5
c1 = 1.5
c2 = 1.5

# Main PSO loop
for iteration in range(iterations):

    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocity[i] = (
            w * velocity[i]
            + c1 * r1 * (pbest[i] - particles[i])
            + c2 * r2 * (gbest - particles[i])
        )

        # Update position
        particles[i] += velocity[i]
        particles[i] = max(low, min(high, particles[i]))

        # Update personal best
        if score(particles[i]) > score(pbest[i]):
            pbest[i] = particles[i]

    # Update global best
    gbest = max(pbest, key=score)

    # Display iteration results
    print("Iteration:", iteration + 1,
          "| Best solution:", gbest,
          "| Fitness:", fitness(gbest))


# Final result
print("\nBest solution:", gbest)
print("Best fitness:", fitness(gbest))
