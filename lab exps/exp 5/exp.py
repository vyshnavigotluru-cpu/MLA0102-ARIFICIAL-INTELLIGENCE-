from collections import deque

def bfs(graph, start, goal):

    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    new_path = path + [neighbour]
                    queue.append(new_path)

    return None


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

start = input("Enter starting city: ").upper()
goal = input("Enter destination city: ").upper()

if start not in graph or goal not in graph:
    print("Invalid city")
else:
    path = bfs(graph, start, goal)

    if path:
        print("Shortest path:", path)
        print("Distance:", len(path) - 1)
    else:
        print("No path found")
