from collections import deque
from typing import Deque
from graph.graph import Graph
from graph.hub import Hub


def _reconstruct(
    graph: Graph,
    parent: dict[str, str],
    start: Hub,
    end: Hub,
) -> list[Hub]:

    path: list[Hub] = []
    current_hub = end.name
    while current_hub != start.name:
        path.append(graph.find_hub(current_hub))
        current_hub = parent[current_hub]

    path.append(start)
    path.reverse()
    return path


def find_path(
    graph: Graph,
    start: Hub,
    end: Hub
) -> list[Hub]:

    queue: Deque[Hub] = deque()
    visited: set[str] = set()
    parent: dict[str, str]= {}
    queue.append(start)
    visited.add(start.name)

    while queue:
        current_hub = queue.popleft()
        if current_hub == end:
            return _reconstruct(graph, parent, start, end)
        neighboring_hubs = graph.get_neighbours(current_hub.name)
        for neighbor in neighboring_hubs:
            if neighbor.name not in visited:
                queue.append(neighbor)
                parent[neighbor.name] = current_hub.name
                visited.add(neighbor.name)

    return []
