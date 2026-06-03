from collections import deque
from typing import Deque
from graph.enums import ZoneType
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
    result: list[list[Hub]] = []

    for path in name_paths:
        hub_path: list[Hub] = []
        for name in path:
            hub = graph.find_hub(name)
            if hub is None:
                raise ValueError(f"Unknown hub '{name}'")
            hub_path.append(hub)
        result.append(hub_path)
    return result


def find_paths(
    graph: Graph,
    start: Hub,
    end: Hub
) -> list[list[Hub]]:

    def priority_count(path: list[Hub]) -> int:
        count = 0
        for hub in path:
            if hub.zone_type == ZoneType.PRIORITY:
                count += 1
        return count

    queue: Deque[Hub] = deque()
    parents: dict[str, list[str]] = {}
    distance: dict[str, int] = {}
    queue.append(start)
    distance[start.name] = 0

    while queue:
        current_hub = queue.popleft()
        neighboring_hubs = graph.get_neighbours(current_hub.name)

        for neighbor in neighboring_hubs:
            if neighbor.zone_type == ZoneType.BLOCKED:
                continue
            if neighbor.name not in distance:
                queue.append(neighbor)
                distance[neighbor.name] = distance[current_hub.name] + 1
                parents[neighbor.name] = [current_hub.name]
            elif distance[neighbor.name] == distance[current_hub.name] + 1:
                parents[neighbor.name].append(current_hub.name)

    if end.name not in parents:
        return []

    paths = _reconstruct(graph, parents, start, end)

    # Sort paths with more PRIORITY zones come first
    paths.sort(
        key=priority_count,
        reverse=True
    )

    return paths
