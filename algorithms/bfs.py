from collections import deque
from typing import Deque
from graph.graph import Graph
from graph.hub import Hub


def _reconstruct(
    graph: Graph,
    parents: dict[str, list[str]],
    start: Hub,
    end: Hub,
) -> list[list[Hub]]:

    def build_paths(current_hub: str) -> list[list[str]]:
        if current_hub == start.name:
            return [[start.name]]

        paths: list[list[str]] = []
        for parent in parents[current_hub]:
            parent_paths = build_paths(parent)
            for path in parent_paths:
                paths.append(path + [current_hub])

        return paths

    name_paths = build_paths(end.name)

    return [
        [graph.find_hub(name) for name in path]
        for path in name_paths
    ]


def find_paths(
    graph: Graph,
    start: Hub,
    end: Hub
) -> list[list[Hub]]:

    queue: Deque[Hub] = deque()
    parents: dict[str, list[str]] = {}
    distance: dict[str, int] = {}
    queue.append(start)
    distance[start.name] = 0

    while queue:
        current_hub = queue.popleft()
        neighboring_hubs = graph.get_neighbours(current_hub.name)

        for neighbor in neighboring_hubs:
            if neighbor.name not in distance:
                queue.append(neighbor)
                distance[neighbor.name] = distance[current_hub.name] + 1
                parents[neighbor.name] = [current_hub.name]
            elif distance[neighbor.name] == distance[current_hub.name] + 1:
                parents[neighbor.name].append(current_hub.name)

    if end.name not in parents:
        return []

    return _reconstruct(graph, parents, start, end)
