import random
import math

# INPUT INSTRUCTIONS:
# 1. Enter the number of cities.
# 2. Enter coordinates of each city as: x y
#    Example:
#    0 0
#    2 3
#    5 2
#    6 6
# 3. Enter number of ants and iterations.
# 4. The algorithm finds a short travelling route.

n = int(input("Enter number of cities: "))

cities = []

for i in range(n):
    x, y = map(float, input("Enter x y coordinates: ").split())
    cities.append((x, y))

ants = int(input("Enter number of ants: "))
iterations = int(input("Enter iterations: "))

dist = [[0] * n for _ in range(n)]
pheromone = [[1.0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        dist[i][j] = math.dist(cities[i], cities[j])

best_route = None
best_distance = float('inf')

for _ in range(iterations):
    for _ in range(ants):

        start = random.randrange(n)
        route = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:
            current = route[-1]

            weights = [
                pheromone[current][j] / (dist[current][j] + 0.001)
                for j in unvisited
            ]

            next_city = random.choices(
                unvisited, weights=weights
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        length = sum(
            dist[route[i]][route[i+1]]
            for i in range(n-1)
        ) + dist[route[-1]][route[0]]

        if length < best_distance:
            best_distance = length
            best_route = route.copy()

        for i in range(n):
            a = route[i]
            b = route[(i+1) % n]
            pheromone[a][b] += 1 / length
            pheromone[b][a] += 1 / length

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= 0.5

print("Best route:", best_route + [best_route[0]])
print("Shortest distance:", best_distance)