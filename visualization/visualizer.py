from algorithms.dead_end_hubs import is_dead_end
from graph.enums import ZoneType
from graph.graph import Graph
import tkinter as tk
from simulation.drone import Drone
from simulation.simulation import Simulation


class Visualizer:
    HUB_RADIUS = 25
    SCALE = 90
    OFFSET = 50
    COLORS = {
    "black": "#1e1e24", "red": "#dc3232", "green": "#59bd59",
    "darkgray": "#555555", "white": "#ffffff", "purple": "#800080",
    "cyan": "#7edfe6", "orange": "#ffa500", "darkred": "#8b0000",
    }

    def __init__(self, graph: Graph) -> None:
        self.graph = graph
        self.root = tk.Tk()
        self.root.title("Drone Simulation")
        self.canvas = tk.Canvas(
            self.root,
            width=2000,
            height=1200,
            bg=self.COLORS["black"]
        )
        self.drone_items: dict[int, int] = {}
        self.canvas.pack()
        self.turn_text = self.canvas.create_text(
            100,
            30,
            text="Turn: 0",
            font=("Arial", 18, "bold"),
            fill=self.COLORS["white"]
        )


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
            + (self.OFFSET / 2)
        )
        y = (
            (hub.y - self.min_y)
            * self.SCALE * 1.8
            + (self.OFFSET * 3)
        )

        return x, y


    def draw_hubs(self) -> None:
        for hub in self.graph.hubs.values():
            x, y = self._hub_position(hub)
            color = self.COLORS["cyan"]

            if hub.zone_type == ZoneType.RESTRICTED:
                color = self.COLORS["orange"]

            if hub.zone_type == ZoneType.BLOCKED:
                color = self.COLORS["darkred"]

            if hub.zone_type == ZoneType.PRIORITY:
                color = self.COLORS["purple"]

            if is_dead_end(self.graph, hub):
                color = self.COLORS["darkgray"]

            if hub == self.graph.start_hub:
                color = self.COLORS["green"]

            if hub == self.graph.end_hub:
                color = self.COLORS["red"]

            self.canvas.create_oval(
                x - self.HUB_RADIUS,
                y - self.HUB_RADIUS,
                x + self.HUB_RADIUS,
                y + self.HUB_RADIUS,
                fill=color,
                outline=self.COLORS["white"],
                width=2
            )

            self.canvas.create_text(
                x,
                y + 35,
                fill=self.COLORS["white"],
                font=("Arial", 8),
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
                fill=self.COLORS["darkgray"],
                width=3
            )

    def draw_drones(self, drones: list[Drone]) -> None:
        drone_radius = self.HUB_RADIUS // 3

        for drone in drones:
            x, y = self._hub_position(
                drone.current_hub
            )
            item = self.canvas.create_oval(
                x - drone_radius,
                y - drone_radius,
                x + drone_radius,
                y + drone_radius,
                fill=self.COLORS["black"]
            )
            drone_name = self.canvas.create_text(
                x,
                y - 20,
                fill=self.COLORS["black"],
                font=("Arial", 8, "bold"),
                text=drone.id
            )
            self.drone_items[drone.id] = {
                "shape": item,
                "text": drone_name
            }


    def move_drones(self, drones: list[Drone]) -> None:
        drone_radius = self.HUB_RADIUS // 3
        for drone in drones:
            x, y = self._hub_position(
                drone.current_hub
            )
            offset = (drone.id % 4) * 4
            x += offset
            y += offset

            self.canvas.coords(
                self.drone_items[drone.id]["shape"],
                x - drone_radius,
                y - drone_radius,
                x + drone_radius,
                y + drone_radius
            )
            self.canvas.coords(
                self.drone_items[drone.id]["text"],
                x,
                y - 20
            )

    def draw_graph(self):
        self.draw_connections()
        self.draw_hubs()


    def run_animation(self, simulation: Simulation) -> None:
        simulation_generator = simulation.simulate()
        def next_step():
            try:
                next(simulation_generator)
                self.move_drones(
                    simulation.drones
                )
                self.canvas.itemconfig(
                    self.turn_text,
                    text=f"Turn: {simulation.turn}"
                )
                self.root.after(
                    500,
                    next_step
                )

            except StopIteration:
                print("Simulation finished")

        next_step()


    def run(self, simulation: Simulation) -> None:
        self.draw_graph()
        self.draw_drones(simulation.drones)
        self.run_animation(simulation)
        self.root.mainloop()
