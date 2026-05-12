from dataclasses import dataclass
from graph.graph import Graph


@dataclass
class ParsedMap:
    graph: Graph
    drone_number: int
