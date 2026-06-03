import tkinter as tk
from visualization.layout import Layout
from .styles import COLORS, HUB_RADIUS
from simulation.drone import Drone


class DroneRenderer:
    def __init__(self, canvas: tk.Canvas, layout: Layout) -> None:
        self.canvas = canvas
        self.layout = layout
        self.drone_items: dict[int, dict[str, int]] = {}

    def draw_drones(self, drones: list[Drone]) -> None:
        drone_radius = HUB_RADIUS // 3

        for drone in drones:
            x, y = self.layout.hub_position(drone.current_hub)

            shape = self.canvas.create_oval(
                x - drone_radius,
                y - drone_radius,
                x + drone_radius,
                y + drone_radius,
                fill=COLORS["black"]
            )

            text = self.canvas.create_text(
                x,
                y - 20,
                fill=COLORS["white"],
                font=("Arial", 8, "bold"),
                text=str(drone.id)
            )

            self.drone_items[drone.id] = {
                "shape": shape,
                "text": text
            }

    def move_drones(self, drones: list[Drone]) -> None:
        drone_radius = HUB_RADIUS // 3

        for drone in drones:
            x, y = self.layout.hub_position(drone.current_hub)

            offset = (drone.id % 4) * 4
            x += offset
            y += offset

            item = self.drone_items[drone.id]

            self.canvas.coords(
                item["shape"],
                x - drone_radius,
                y - drone_radius,
                x + drone_radius,
                y + drone_radius
            )

            self.canvas.coords(
                item["text"],
                x,
                y - 20
            )
