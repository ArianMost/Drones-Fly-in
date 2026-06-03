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

        # Final validation
        if drone_number is None:
            raise ValueError("Missing nb_drones definition")

        if graph.start_hub is None:
            raise ValueError("Missing start hub")

        if graph.end_hub is None:
            raise ValueError("Missing end hub")

        return ParsedMap(graph, drone_number)


def _parse_nb_drones(line: str) -> int:
    value = line.replace("nb_drones:", "").strip()
    try:
        drone_number = int(value)
    except ValueError as e:
        raise ValueError(f"Invalid drone number '{value}'") from e

    if drone_number < 0:
        raise ValueError("Drone number cannot be negative")

    return drone_number


def _parse_hub(line: str, hub_type: str) -> Hub:
    color = "none"
    zone_type = ZoneType.NORMAL
    max_drones = 1

    line = line.replace(f"{hub_type}:", "").strip()
    parts = line.split()
    if len(parts) < 3:
        raise ValueError(
            f"Invalid hub definition '{line}'. "
            "Expected: <name> <x> <y>"
        )
    hub_name = parts[0]

    try:
        x = int(parts[1])
        y = int(parts[2])
    except ValueError as e:
        raise ValueError(
            f"Invalid coordinates for hub '{hub_name}'"
        ) from e

    # Parse color
    if "color=" in line:
        match = re.search(r"color=([^\]\s]+)", line)
        if match:
            color = match.group(1)

    # Parse zone
    if "zone=" in line:
        match = re.search(r"zone=([^\]\s]+)", line)
        if match:
            zone_str = match.group(1).upper()
            try:
                zone_type = ZoneType[zone_str]
            except KeyError as e:
                raise ValueError(
                    f"Unknown zone type '{zone_str}'. "
                ) from e

    # Parse max_drones
    if "max_drones=" in line:
        match = re.search(r"max_drones=([^\]\s]+)", line)
        if match:
            max_drones = int(match.group(1))
            try:
                max_drones = int(match.group(1))
            except ValueError as e:
                raise ValueError(
                    f"Invalid max_drones value for hub '{hub_name}'"
                ) from e

            if max_drones <= 0:
                raise ValueError(
                    f"max_drones must be positive for hub '{hub_name}'"
                )

    return Hub(hub_name, x, y, zone_type, max_drones, color)


def _parse_connection(line: str, graph: Graph) -> Connection:
    max_link_capacity = 1

    line = line.replace("connection:", "").strip()
    parts = line.split()
    if not parts:
        raise ValueError(
            "Invalid connection definition"
        )
    hubs = parts[0]

    if "-" not in hubs:
        raise ValueError(
            f"Invalid connection format '{hubs}'. "
            "Expected: source-destination"
        )
    source_name, destination_name = hubs.split("-")

    if source_name == destination_name:
        raise ValueError(
            "A hub cannot connect to itself"
        )

    # Parse max_link_capacity
    if "max_link_capacity=" in line:
        match = re.search(r"max_link_capacity=([^\]\s]+)", line)
        if match:
            try:
                max_link_capacity = int(match.group(1))
            except ValueError as e:
                raise ValueError(
                    "Invalid max_link_capacity value"
                ) from e

            if max_link_capacity <= 0:
                raise ValueError(
                    "max_link_capacity must be positive"
                )

    source_hub = graph.find_hub(source_name)
    if source_hub is None:
        raise ValueError(f"Unknown hub '{source_name}'")

    destination_hub = graph.find_hub(destination_name)
    if destination_hub is None:
        raise ValueError(f"Unknown hub '{destination_name}'")

    return Connection(source_hub, destination_hub, max_link_capacity)
