from algorithms.bfs import find_path
from graph.enums import ZoneType
from graph.graph import Graph
from graph.hub import Hub
from simulation.drone import Drone


class Simulation:
    def __init__(self, graph: Graph, drone_number: int) -> None:
        self.drone_number = drone_number
        self.graph = graph
        self.drones: list[Drone] = []


    def _plan_moves(
            self,
            end_hub: Hub,
        ) -> list[tuple[Drone, Hub]]:
        planned_moves: list[tuple[Drone, Hub]] = []
        occupied_hubs = {
            d.current_hub.name
            for d in self.drones
            if d.current_hub != end_hub}

        for drone in self.drones:
            if drone.current_hub == end_hub:
                continue
            if drone.wait_turns > 0:
                drone.wait_turns -= 1
                continue
            if drone.path_index + 1 < len(drone.path):
                next_hub = drone.path[drone.path_index + 1]
                if (
                    next_hub == end_hub
                    or next_hub.name not in occupied_hubs
                ):
                    planned_moves.append((drone, next_hub))
                    if next_hub != end_hub:
                        occupied_hubs.add(next_hub.name)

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
        start_hub = self.graph.find_hub("start")
        end_hub = self.graph.find_hub("goal")
        path = find_path(
            self.graph,
            start_hub,
            end_hub
        )

        if not path:
            raise ValueError("No path found")

        for i in range(self.drone_number):
            drone = Drone(
                id= i + 1,
                path= path,
                current_hub= start_hub,
            )
            self.drones.append(drone)

        while not all(
            drone.current_hub == end_hub
            for drone in self.drones
        ):
            planned_moves = self._plan_moves(end_hub)
            movements = self._move_drone(planned_moves)
            print(" ".join(movements))
