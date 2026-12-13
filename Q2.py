from collections import deque

graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [8],
    5: [8],
    6: [8],
    7: [8],
    8: []
}

def bfs(start, goal):
    visited = set()
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            if node == goal:
                return
            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)
    print("\nGoal node not found")

start = int(input("Enter initial node: "))
goal = int(input("Enter goal node: "))
print("BFS Traversal:")
bfs(start, goal)
