
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

h = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 5,
    'E': 2,
    'F': 3,
    'G': 0
}

start = input("Enter start city: ")
goal = input("Enter destination city: ")

queue = [(h[start], start, [start])]
visited = set()

while queue:
    queue.sort()

    value, city, path = queue.pop(0)

    if city == goal:
        print("Path Found:", path)
        break

    if city not in visited:
        visited.add(city)

        for neighbor in graph[city]:
            if neighbor not in visited:
                queue.append(
                    (h[neighbor], neighbor,
                     path + [neighbor]))
else:
    print("No path found")
