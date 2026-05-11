from dataclasses import dataclass
from graph.enums import ZoneType

@dataclass
class Hub:
    name: str
    x: int
    y: int
    zone_type: ZoneType
    max_drones_number: int
