import sys
from algorithms.bfs import find_paths
from parser.parser import Parser
from simulation.simulation import Simulation
from visualization.visualizer import Visualizer

def main() -> None:
    if len(sys.argv) != 2:
        print(
            "Usage: python3 main.py <map_file>"
        )
        return
    map_path = sys.argv[1]
    parser = Parser()
    parsed_map = parser.parse(map_path)
    simulation = Simulation(parsed_map.graph, parsed_map.drone_number)
    simulation.initialize_drones()
    visualizer = Visualizer(parsed_map.graph)
    visualizer.run(simulation)


if __name__ == "__main__":
    main()
