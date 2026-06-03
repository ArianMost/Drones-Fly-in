from dataclasses import dataclass
from graph.hub import Hub


@dataclass(eq=True, frozen=True)
class Connection:
    source: Hub
    destination: Hub
    capacity: int = 1
