import sys
from parser.parser import Parser
from simulation.simulation import Simulation
from visualization.visualizer import Visualizer


def main() -> None:
    has_capacity_info = False
    if len(sys.argv) < 2:
        print(
            "Usage: python3 main.py <map_file>"
        )
        return

    if sys.argv[1] == "--capacity-info":
        map_path = sys.argv[2]
        has_capacity_info = True
    else:
        map_path = sys.argv[1]

    parser = Parser()

    try:
        parsed_map = parser.parse(map_path)

        simulation = Simulation(
            parsed_map.graph,
            parsed_map.drone_number,
            has_capacity_info)
        simulation.initialize_drones()

        visualizer = Visualizer(parsed_map.graph)
        visualizer.run(simulation)

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
