from algorithms.bfs import find_path
from drone.movement import simulate_drone_movements
from graph.graph import build_graph
from parser.parser import parse_map_file
from visualization.terminal_renderer import print_output


def main() -> None:
    parse_map_file()
    build_graph()
    find_path()
    simulate_drone_movements()
    print_output()


if __name__ == "__main__":
    main()
