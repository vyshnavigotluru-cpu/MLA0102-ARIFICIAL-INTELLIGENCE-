
import heapq

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 3), ('E', 5)],
    'C': [('D', 1)],
    'D': [('E', 2)],
    'E': []
}

start = input("Enter start city: ")
goal = input("Enter destination city: ")

queue = [(0, start, [start])]
visited = set()

while queue:
    cost, city, path = heapq.heappop(queue)

    if city == goal:
        print("Shortest Path:", path)
        print("Minimum Cost:", cost)
        break

    if city not in visited:
        visited.add(city)

        for neighbor, distance in graph[city]:
            heapq.heappush(queue,
                (cost + distance, neighbor,
                 path + [neighbor]))
else:
    print("No route found")
