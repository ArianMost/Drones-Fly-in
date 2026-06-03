from graph.graph import Graph
from graph.hub import Hub


class Layout:
    def __init__(
            self,
            graph: Graph,
            scale: int = 90,
            offset: int = 50
    ) -> None:
        self.graph = graph
        self.scale = scale
        self.offset = offset

        self.min_x = min(h.x for h in graph.hubs.values())
        self.min_y = min(h.y for h in graph.hubs.values())

    def hub_position(self, hub: Hub) -> tuple[float, float]:
        x = float((hub.x - self.min_x) * self.scale + (self.offset / 2))
        y = float((hub.y - self.min_y) * self.scale * 1.8 + (self.offset * 3))
        return x, y
