import heapq
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
heuristics = {
    'A': 6,
    'B': 2,  
    'C': 4,  
    'D': 3,
    'E': 1,
    'F': 0
}
def greedy_best_first_search(graph, heuristics, start, goal):
    pq = [(heuristics[start], start, [start])]
    visited = set()
    while pq:
        h_value, current, path = heapq.heappop(pq)

        if current == goal:
            return path

        if current in visited:
            continue

        visited.add(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                heapq.heappush(pq, (heuristics[neighbor], neighbor, path + [neighbor]))

    return None  

result = greedy_best_first_search(graph, heuristics, 'A', 'F')
print(f"Path found from A to F: {result}")