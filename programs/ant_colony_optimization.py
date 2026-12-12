import random
import math

# INPUT:
# Enter number of cities.
# Enter each city's coordinates as: x y
# Example: 0 0
#          2 3
#          5 2
# Enter number of ants and iterations.

n = int(input("Number of cities: "))
cities = [tuple(map(float, input("Enter x y: ").split()))
          for _ in range(n)]

ants = int(input("Number of ants: "))
iterations = int(input("Iterations: "))

# Distance and pheromone matrices
d = [[math.dist(cities[i], cities[j]) for j in range(n)]
     for i in range(n)]

p = [[1.0]*n for _ in range(n)]

best_route = None
best_dist = float('inf')

for it in range(iterations):
    for _ in range(ants):

        start = random.randrange(n)
        route = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        # Construct route
        while unvisited:
            c = route[-1]
            weights = [p[c][j]/(d[c][j]+0.001)
                       for j in unvisited]

            nxt = random.choices(unvisited, weights)[0]
            route.append(nxt)
            unvisited.remove(nxt)

        # Calculate route distance
        length = sum(d[route[i]][route[i+1]]
                     for i in range(n-1)) + d[route[-1]][route[0]]

        if length < best_dist:
            best_dist = length
            best_route = route.copy()

        # Pheromone deposit
        for i in range(n):
            a, b = route[i], route[(i+1) % n]
            p[a][b] += 1/length
            p[b][a] += 1/length

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            p[i][j] *= 0.5

    print("Iteration:", it+1,
          "Route:", best_route+[best_route[0]],
          "Distance:", best_dist)

print("\nBest route:", best_route+[best_route[0]])
print("Shortest distance:", best_dist)