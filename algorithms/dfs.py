from graph.graph import Graph
from graph.hub import Hub


def find_viable_path(
    graph: Graph,
    start: Hub,
    end: Hub,
) -> list[Hub]:

    visited: set[str] = set()

    def dfs(
        current: Hub,
        path: list[Hub],
    ) -> list[Hub]:
        if current == end:
            return path

        visited.add(current.name)
        neighbors = graph.get_neighbours(current.name)

        for neighbor in neighbors:
            if neighbor.name not in visited:
                result = dfs(
                    neighbor,
                    path + [neighbor]
                )
                if result:
                    return result
        return []

    return dfs(start, [start])
