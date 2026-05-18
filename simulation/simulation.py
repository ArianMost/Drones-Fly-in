from algorithms.bfs import find_paths
from graph.enums import ZoneType
from graph.graph import Graph
from graph.hub import Hub
from simulation.drone import Drone


class Simulation:
    def __init__(self, graph: Graph, drone_number: int) -> None:
        self.drone_number = drone_number
        self.graph = graph
        self.drones: list[Drone] = []


    def _occupied_map(
        self,
        end_hub: Hub
    ) -> dict[str, int]:
        occupied_hubs: dict[str, int] = {}
        for d in self.drones:
            if d.current_hub == end_hub:
                continue
            current_hub_name = d.current_hub.name
            value = occupied_hubs.get(current_hub_name, 0) + 1
            occupied_hubs[current_hub_name] = value

        return occupied_hubs


    def _plan_moves(
            self,
            end_hub: Hub,
        ) -> list[tuple[Drone, Hub]]:
        planned_moves: list[tuple[Drone, Hub]] = []
        connection_usage: dict[tuple[str, str], int] = {}
        occupied_hubs = self._occupied_map(end_hub)

        for drone in self.drones:
            if drone.current_hub == end_hub:
                continue
            if drone.wait_turns > 0:
                drone.wait_turns -= 1
                continue
            if drone.path_index + 1 >= len(drone.path):
                continue
            next_hub = drone.path[drone.path_index + 1]
            connection_usage_key = (
                drone.current_hub.name,
                next_hub.name
            )
            connection = self.graph.find_connection(drone.current_hub, next_hub)
            if connection is None:
                continue
            if (
                (
                    next_hub == end_hub
                    or
                    occupied_hubs.get(next_hub.name, 0) < next_hub.max_drones_number
                )
                and
                connection_usage.get(connection_usage_key, 0) < connection.capacity
            ):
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
                if next_hub != end_hub:
                    value = occupied_hubs.get(next_hub.name, 0) + 1
                    occupied_hubs[next_hub.name] = value

            else:
                alternative_paths = find_paths(
                    self.graph,
                    drone.current_hub,
                    end_hub
                )
                for path_alt in alternative_paths:
                    if path_alt != drone.path[drone.path_index:]:
                        drone.path = path_alt
                        drone.path_index = 0
                        break

        return planned_moves


    def _move_drone(
            self,
            planned_moves: list[tuple[Drone, Hub]]
        ) -> list[str]:
        movements: list[str] = []
        for drone, next_hub in planned_moves:
            drone.current_hub = next_hub
            drone.path_index += 1
            if next_hub.zone_type == ZoneType.RESTRICTED:
                drone.wait_turns = 1
            movements.append(f"D{drone.id}-{next_hub.name}")

        return movements


    def simulate(self) -> None:
        paths = find_paths(
            self.graph,
            self.graph.start_hub,
            self.graph.end_hub
        )

        if not paths:
            raise ValueError("No path found")

        for i in range(self.drone_number):
            drone = Drone(
                id= i + 1,
                path= paths[i % len(paths)],
                current_hub= self.graph.start_hub,
            )
            self.drones.append(drone)

        while not all(
            drone.current_hub == self.graph.end_hub
            for drone in self.drones
        ):
            planned_moves = self._plan_moves(self.graph.end_hub)
            movements = self._move_drone(planned_moves)
            print(" ".join(movements))
