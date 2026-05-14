from algorithms.bfs import find_path
from graph.graph import Graph
from graph.hub import Hub
from simulation.drone import Drone


class Simulation:
    def __init__(self, graph: Graph, drone_number: int) -> None:
        self.drone_number = drone_number
        self.graph = graph
        self.drones: list[Hub] = []

    def simulate(self) -> None:
        path = find_path(
            self.graph,
            self.graph.find_hub("start"),
            self.graph.find_hub("goal")
        )

        for i in range(self.drone_number):
            drone = Drone(
                id= i + 1,
                path= path,
                current_hub=self.graph.find_hub("start"),
            )
            self.drones.append(drone)
