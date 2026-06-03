from typing import Generator

from algorithms.bfs import find_paths
from graph.enums import ZoneType
from graph.graph import Graph
from graph.hub import Hub
from simulation.drone import Drone


class Simulation:
    def __init__(self, graph: Graph, drone_number: int, has_capacity_info: bool) -> None:
        self.drone_number = drone_number
        self.graph = graph
        self.drones: list[Drone] = []
        self.turn = 0
        self.has_capacity_info = has_capacity_info

    def initialize_drones(self) -> None:
        if not self.graph.start_hub or not self.graph.end_hub:
            return None
        paths = find_paths(
            self.graph,
            self.graph.start_hub,
            self.graph.end_hub
        )

        if not paths:
            raise ValueError("No valid path found!")

        for i in range(self.drone_number):
            drone = Drone(
                id=i + 1,
                path=paths[i % len(paths)],
                current_hub=self.graph.start_hub,
            )
            self.drones.append(drone)

    def _occupied_map(self) -> dict[str, int]:
        occupied_hubs: dict[str, int] = {}
        for d in self.drones:
            if d.current_hub == self.graph.end_hub:
                continue
            current_hub_name = d.current_hub.name
            value = occupied_hubs.get(current_hub_name, 0) + 1
            occupied_hubs[current_hub_name] = value

        return occupied_hubs

    def _plan_moves(self) -> tuple[list[tuple[Drone, Hub]], dict[tuple[str, str], int]]:
        planned_moves: list[tuple[Drone, Hub]] = []
        connection_usage: dict[tuple[str, str], int] = {}
        occupied_hubs = self._occupied_map()

        for drone in self.drones:
            if drone.current_hub == self.graph.end_hub:
                continue
            if drone.wait_turns > 0:
                drone.wait_turns -= 1
                if drone.wait_turns == 0:
                    planned_moves.append((drone, drone.current_hub))
                continue
            if drone.path_index + 1 >= len(drone.path):
                continue
            next_hub = drone.path[drone.path_index + 1]
            connection_usage_key = (
                drone.current_hub.name,
                next_hub.name
            )
            connection = self.graph.find_connection(
                drone.current_hub,
                next_hub
            )
            if connection is None:
                continue

            hub_has_capacity = (
                next_hub == self.graph.end_hub
                or occupied_hubs.get(
                    next_hub.name,
                    0
                ) < next_hub.max_drones_number
            )

            connection_has_capacity = (
                connection_usage.get(
                    connection_usage_key,
                    0
                ) < connection.capacity
            )

            if hub_has_capacity and connection_has_capacity:
                planned_moves.append((drone, next_hub))

                # Drone leaves current hub
                current_hub = drone.current_hub.name
                occupied_hubs[current_hub] -= 1
                if occupied_hubs[current_hub] < 1:
                    del occupied_hubs[current_hub]

                # Increase the connection usage counter
                connection_usage[connection_usage_key] = (
                    connection_usage.get(connection_usage_key, 0) + 1
                )

                # Drone occupies next hub
                if next_hub != self.graph.end_hub:
                    value = occupied_hubs.get(next_hub.name, 0) + 1
                    occupied_hubs[next_hub.name] = value

        return planned_moves, connection_usage

    def _move_drone(
        self,
        planned_moves: list[tuple[Drone, Hub]]
    ) -> list[str]:
        movements: list[str] = []
        for drone, next_hub in planned_moves:
            # handle the movement of the drones getting in the restricted zones
            if next_hub == drone.current_hub:
                movements.append(f"D{drone.id}-{next_hub.name}")
                continue

            prev_hub = drone.current_hub
            drone.current_hub = next_hub
            drone.path_index += 1
            if next_hub.zone_type == ZoneType.RESTRICTED:
                drone.wait_turns = 1
                movements.append(f"D{drone.id}-{prev_hub}-{next_hub}")
            else:
                movements.append(f"D{drone.id}-{next_hub.name}")

        return movements

    def simulate(self) -> Generator[list[str], None, None]:
        while not all(
            drone.current_hub == self.graph.end_hub
            for drone in self.drones
        ):
            if self.graph.end_hub is None:
                raise ValueError("Missing end hub")
            planned_moves, connection_usage = self._plan_moves()
            movements = self._move_drone(planned_moves)
            print(" ".join(movements))
            if self.has_capacity_info:
                print(f"Turn {self.turn + 1}")
                occupied_hubs = self._occupied_map()
                for drone, next_hub in planned_moves:
                    print(f"Zone {next_hub.name}: {occupied_hubs.get(next_hub.name, 0)}/{next_hub.max_drones_number}")

                    connection = self.graph.find_connection(drone.path[drone.path_index-1], drone.current_hub)
                    coonection_usage_key = (
                        drone.path[drone.path_index-1].name,
                        next_hub.name
                    )
                    print(f"Connection {connection.source}-{connection.destination}: {connection_usage.get(coonection_usage_key, 0)}/{connection.capacity}")
            self.turn += 1
            yield movements
