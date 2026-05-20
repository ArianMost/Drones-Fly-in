from graph.enums import ZoneType
from graph.graph import Graph
import tkinter as tk


class Visualizer:

    HUB_RADIUS = 20
    SCALE = 100
    OFFSET = 100

    def __init__(self, graph: Graph) -> None:
        self.graph = graph
        self.root = tk.Tk()
        self.root.title("Drone Simulation")
        self.canvas = tk.Canvas(
            self.root,
            width=1600,
            height=800,
            bg="white"
        )

        self.canvas.pack()


    def _hub_position(self, hub):
        self.min_x = min(
            hub.x for hub in self.graph.hubs.values()
        )
        self.min_y = min(
            hub.y for hub in self.graph.hubs.values()
        )
        x = (
            (hub.x - self.min_x)
            * self.SCALE
            + self.OFFSET
        )

        y = (
            (hub.y - self.min_y)
            * self.SCALE
            + self.OFFSET
        )
        return x, y


    def draw_hubs(self) -> None:
        for hub in self.graph.hubs.values():
            x, y = self._hub_position(hub)
            color = "lightblue"

            if hub.zone_type == ZoneType.RESTRICTED:
                color = "orange"

            if hub == self.graph.start_hub:
                color = "green"

            if hub == self.graph.end_hub:
                color = "red"

            self.canvas.create_oval(
                x - self.HUB_RADIUS,
                y - self.HUB_RADIUS,
                x + self.HUB_RADIUS,
                y + self.HUB_RADIUS,
                fill=color,
                outline="black",
                width=2
            )

            self.canvas.create_text(
                x,
                y,
                text=hub.name
            )


    def draw_connections(self) -> None:
        for connection in self.graph.connections:
            x1, y1 = self._hub_position(connection.source)
            x2, y2 = self._hub_position(connection.destination)

            self.canvas.create_line(
                x1,
                y1,
                x2,
                y2,
                width=2
            )


    def draw_graph(self):
        self.draw_hubs()
        self.draw_connections()


    def run(self) -> None:
        self.draw_graph()
        self.root.mainloop()


    def draw_drones(self):
        pass


    def run_animation(self):
        pass

