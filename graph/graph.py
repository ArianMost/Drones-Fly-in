from graph.hub import Hub
from graph.connection import Connection


class Graph:
    def __init__(self) -> None:
        self.hubs: dict[str, Hub] = {}
        self.connections: list[Connection] = []
        self.adjacency_list: dict[str, list[Connection]] = {}
        self.start_hub: Hub | None = None
        self.end_hub: Hub | None = None

    def add_hub(self, hub: Hub) -> None:
        if hub.name in self.hubs:
            raise ValueError(f"Hub '{hub.name}' already exists!")

        self.hubs[hub.name] = hub
        self.adjacency_list[hub.name] = []

        if hub.name == "start":
            self.start_hub = hub
        elif hub.name == "goal":
            self.end_hub = hub

    def find_hub(self, name: str) -> Hub | None:
        return self.hubs.get(name)

    def add_connection(self, connection: Connection) -> None:
        if connection in self.connections:
            raise ValueError("This connection already exists!")

        self.connections.append(connection)
        self.adjacency_list[connection.source.name].append(connection)
        self.adjacency_list[connection.destination.name].append(connection)

    def get_neighbours(self, hub_name: str) -> list[Hub]:
        hubs: list[Hub] = []
        connections = self.adjacency_list.get(hub_name, [])
        for connection in connections:
            if connection.source.name == hub_name:
                hubs.append(connection.destination)
            else:
                hubs.append(connection.source)

        return hubs

    def find_connection(
        self,
        source: Hub,
        dest: Hub,
    ) -> Connection | None:
        for connection in self.connections:
            if (
                (
                    source == connection.source
                    and dest == connection.destination
                )
                or
                (
                    source == connection.destination
                    and dest == connection.source
                )
            ):
                return connection
        return None
