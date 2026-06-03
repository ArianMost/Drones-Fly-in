from dataclasses import dataclass
from graph.enums import ZoneType


@dataclass
class Hub:
    name: str
    x: int
    y: int
    zone_type: ZoneType = ZoneType.NORMAL
    max_drones_number: int = 1
    color: str = "none"

    def __str__(self) -> str:
        return self.name
