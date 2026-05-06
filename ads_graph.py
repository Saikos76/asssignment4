from collections import deque
import heapq

graph = {
    'A': ['C', 'B', 'D'],
    'B': ['A', 'C', 'E', 'G'],
    'C': ['A', 'B', 'D'],
    'D': ['C', 'A'],
    'E': ['G', 'F', 'B'],
    'F': ['G', 'E'],
    'G': ['F', 'B']
}

def dfs(node, visited):
    visited.add(node)
    print(node, end=' ')

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)


def bfs(start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=' ')

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


# NOTE:

weighted_graph = {
    'Edinburgh': [('Glasgow', 50), ('Stirling', 40)],
    'Glasgow': [('Perth', 100)],
    'Stirling': [('Perth', 60)],
    'Perth': [('Dundee', 30)],
    'Dundee': []
}

def dijkstra(start, target):
    pq = [(0, start)]
    distances = {node: float('inf') for node in weighted_graph}
    distances[start] = 0
    previous = {}

    while pq:
        current_dist, node = heapq.heappop(pq)

        if node == target:
            break

        for neighbor, weight in weighted_graph[node]:
            distance = current_dist + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = node
                heapq.heappush(pq, (distance, neighbor))

    path = []
    current = target

    while current in previous:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    print("\nShortest path (Edinburgh → Dundee):")
    print(" -> ".join(path))
    print("Total distance:", distances[target])

def main():

    print("TASK 1 - DFS:")
    visited = set()
    dfs('A', visited)

    print("\n\nTASK 2 - BFS:")
    bfs('A')

    print("\n\nTASK 4 - DIJKSTRA:")
    dijkstra('Edinburgh', 'Dundee')


if __name__ == "__main__":
    main()