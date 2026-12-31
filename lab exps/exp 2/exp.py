from collections import deque

def water_jug(cap1, cap2, target):
    queue = deque([(0, 0)])
    visited = set()
    parent = {}

    while queue:
        x, y = queue.popleft()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        if x == target or y == target:
            print("Solution found:")
            print((x, y))

            path = []
            state = (x, y)

            while state in parent:
                path.append(state)
                state = parent[state]

            path.append((0, 0))

            for step in reversed(path):
                print(step)

            return

        states = [
            (cap1, y),
            (x, cap2),
            (0, y),
            (x, 0),
            (x - min(x, cap2-y), y + min(x, cap2-y)),
            (x + min(y, cap1-x), y - min(y, cap1-x))
        ]

        for state in states:
            if state not in visited and state not in parent:
                parent[state] = (x, y)
                queue.append(state)

    print("No solution")


water_jug(4, 3, 2)
