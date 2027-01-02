
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('D', 1)],
    'D': [('G', 2)],
    'E': [('G', 3)],
    'G': []
}

h = {
    'A': 6,
    'B': 5,
    'C': 3,
    'D': 2,
    'E': 3,
    'G': 0
}

start = input("Enter start city: ")
goal = input("Enter destination city: ")

queue = [(h[start], 0, start, [start])]
visited = set()

while queue:
    queue.sort()

    f, cost, city, path = queue.pop(0)

    if city == goal:
        print("Optimal Path:", path)
        print("Total Cost:", cost)
        break

    if city not in visited:
        visited.add(city)

        for neighbor, distance in graph[city]:
            if neighbor not in visited:
                new_cost = cost + distance
                new_f = new_cost + h[neighbor]

                queue.append(
                    (new_f, new_cost, neighbor,
                     path + [neighbor]))
else:
    print("No path found")
