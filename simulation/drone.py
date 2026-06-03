from dataclasses import dataclass
from graph.hub import Hub


@dataclass
class Drone:
    id: int
    path: list[Hub]
    current_hub: Hub
    path_index: int = 0
    wait_turns: int = 0
