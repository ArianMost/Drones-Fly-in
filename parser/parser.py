import re
from graph.connection import Connection
from graph.enums import ZoneType
from graph.graph import Graph
from graph.hub import Hub
from parser.parsed_map import ParsedMap


class Parser:
    def parse(self, path: str) -> ParsedMap:
        graph = Graph()
        drone_number: int | None = None
        with open(path) as file:
            for line in file:
                if not line.strip() or line.strip().startswith("#"):
                    continue
                if line.startswith("nb_drones:"):
                    drone_number = _parse_nb_drones(line)
                elif line.startswith("start_hub:"):
                    graph.add_hub(_parse_hub(line, "start_hub"))
                elif line.startswith("hub:"):
                    graph.add_hub(_parse_hub(line, "hub"))
                elif line.startswith("end_hub:"):
                    graph.add_hub(_parse_hub(line, "end_hub"))
                elif line.startswith("connection:"):
                    graph.add_connection(_parse_connection(line, graph))
        return ParsedMap(graph, drone_number)

def _parse_nb_drones(line: str) -> int:
    line = line.replace("nb_drones:", "")
    return int(line.strip())


def _parse_hub(line: str, hub_type: str) -> Hub:
    color = "none"
    zone_type = ZoneType.NORMAL
    max_drones = 1

    line = line.replace(f"{hub_type}:", "").strip()
    parts = line.split()
    hub_name = parts[0]
    x = int(parts[1])
    y = int(parts[2])

    if "color=" in line:
        match = re.search(r"color=([^\]\s]+)", line)
        if match:
            color = match.group(1)
    if "zone=" in line:
        match = re.search(r"zone=([^\]\s]+)", line)
        if match:
            zone_str = match.group(1).upper()
            zone_type = ZoneType[zone_str]
    if "max_drones=" in line:
        match = re.search(r"max_drones=([^\]\s]+)", line)
        if match:
            max_drones = int(match.group(1))

    return Hub(hub_name, x, y, zone_type, max_drones, color)


def _parse_connection(line: str, graph: Graph) -> Connection:
    max_link_capacity = 1

    line = line.replace("connection:", "").strip()
    hubs = line.split()[0]
    source_name, destination_name = hubs.split("-")
    if "max_link_capacity=" in line:
        match = re.search(r"max_link_capacity=([^\]\s]+)", line)
        if match:
            max_link_capacity = int(match.group(1))

    source_hub = graph.find_hub(source_name)
    if source_hub is None:
        raise ValueError(f"Unknown hub '{source_name}'")

    destination_hub = graph.find_hub(destination_name)
    if destination_hub is None:
        raise ValueError(f"Unknown hub '{destination_name}'")

    return Connection(source_hub, destination_hub, max_link_capacity)
