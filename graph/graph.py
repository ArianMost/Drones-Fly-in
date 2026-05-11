from graph.hub import Hub
from graph.connection import Connection


class Graph:
    def __init__(self) -> None:
        self.hubs: dict[str, Hub] = {}
        self.connections: list[Connection] = []
        self.adjacency_list: dict[str, list[Connection]] = {}

    def add_hub(self, hub: Hub) -> None:
        pass

    def find_hub(self, name: str) -> Hub | None:
        pass

    def add_connection(self, connection: Connection) -> None:
        pass

    def adjacency_list():
        pass

    def get_neighbours(self, hub_name: str) -> list[Hub]:
        pass
