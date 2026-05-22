from graph.graph import Graph
from graph.hub import Hub


def is_dead_end(graph: Graph, hub: Hub) -> bool:
    if hub == graph.start_hub or hub == graph.end_hub:
        return False

    return len(graph.get_neighbours(hub.name)) <= 1
