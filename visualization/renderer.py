import tkinter as tk
from graph.enums import ZoneType
from algorithms.dead_end_hubs import is_dead_end
from graph.graph import Graph
from .styles import COLORS, HUB_RADIUS, RAINBOW_COLORS
from visualization.layout import Layout


class GraphRenderer:
    def __init__(self, canvas: tk.Canvas, graph: Graph, layout: Layout):
        self.canvas = canvas
        self.graph = graph
        self.layout = layout

    def draw_hubs(self) -> None:

        def is_valid_color(color: str) -> bool:
            root = tk.Tk()
            root.withdraw()
            try:
                root.winfo_rgb(color)
                return True
            except tk.TclError:
                return False
            finally:
                root.destroy()

        for hub in self.graph.hubs.values():
            x, y = self.layout.hub_position(hub)
            color = COLORS["cyan"]

            # Colors of special zones
            if hub.zone_type == ZoneType.RESTRICTED:
                color = COLORS["orange"]
            if hub.zone_type == ZoneType.BLOCKED:
                color = COLORS["darkred"]
            if hub.zone_type == ZoneType.PRIORITY:
                color = COLORS["purple"]
            if is_dead_end(self.graph, hub):
                color = COLORS["darkgray"]

            # Color received from the input
            if hub.color is not None and is_valid_color(hub.color):
                color = hub.color

            if hub.zone_type == ZoneType.RESTRICTED:
                ring_offset = 6
                self.canvas.create_oval(
                    x - HUB_RADIUS - ring_offset,
                    y - HUB_RADIUS - ring_offset,
                    x + HUB_RADIUS + ring_offset,
                    y + HUB_RADIUS + ring_offset,
                    fill="",
                    outline=COLORS["orange"],
                    width=2
                )

            # Color of start and end hubs
            if hub == self.graph.start_hub:
                color = COLORS["green"]
            if hub == self.graph.end_hub:
                color = COLORS["red"]

            self.canvas.create_oval(
                x - HUB_RADIUS,
                y - HUB_RADIUS,
                x + HUB_RADIUS,
                y + HUB_RADIUS,
                fill=color,
                outline=COLORS["white"],
                width=2
            )

            if hub.color == "rainbow":
                self._draw_rainbow_hub(x, y, hub.name)
            else:
                self.canvas.create_text(
                    x,
                    y + 35,
                    fill=COLORS["white"],
                    font=("Arial", 8),
                    text=hub.name
                )

    def draw_connections(self) -> None:
        for conn in self.graph.connections:
            x1, y1 = self.layout.hub_position(conn.source)
            x2, y2 = self.layout.hub_position(conn.destination)

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=COLORS["darkgray"],
                width=3
            )

    def _draw_rainbow_hub(self, x: float, y: float, name: str) -> None:
        x1 = x - HUB_RADIUS
        y1 = y - HUB_RADIUS
        x2 = x + HUB_RADIUS
        y2 = y + HUB_RADIUS

        extent = 360 / len(RAINBOW_COLORS)

        for i, rainbow_color in enumerate(RAINBOW_COLORS):
            self.canvas.create_arc(
                x1,
                y1,
                x2,
                y2,
                start=i * extent,
                extent=extent,
                fill=rainbow_color,
                outline=rainbow_color,
                style="pieslice",
            )
            self.canvas.create_text(
                x,
                y + 35,
                fill=COLORS["white"],
                font=("Arial", 8),
                text=name
            )
