from collections import deque
from typing import Deque
from graph.graph import Graph
from graph.hub import Hub


class BFS:

    def find_path(
        self,
        graph: Graph,
        start: Hub,
        end: Hub
    ) -> list[Hub]:
        def _reconstruct(
                graph: Graph,
                parent: dict[str, str],
                start: Hub,
                end: Hub,
        ) -> list[Hub]:
            pass

        queue: Deque[Hub] = deque()
        visited: set[str] = set()
        parent: dict[str, str]= {}
        queue.append(start)
        visited.add(start.name)

        while queue:
            current_hub = queue.popleft()
            if current_hub == end:
                _reconstruct(self, graph, parent, start, end)
            neighboring_hubs = graph.get_neighbours(current_hub.name)
            for neighbor in neighboring_hubs:
                if neighbor.name not in visited:
                    queue.append(neighbor)
                    parent[neighbor.name] = current_hub.name
                    visited.add(neighbor.name)


