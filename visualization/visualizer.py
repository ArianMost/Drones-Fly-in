from graph.graph import Graph
import tkinter as tk
from simulation.simulation import Simulation
from .styles import COLORS
from .drone_renderer import DroneRenderer
from .layout import Layout
from .renderer import GraphRenderer


class Visualizer:
    def __init__(self, graph: Graph) -> None:
        self.graph = graph
        self.root = tk.Tk()
        self.root.title("Drone Simulation")
        self.canvas = tk.Canvas(
            self.root,
            width=2000,
            height=1200,
            bg=COLORS["black"]
        )
        self.canvas.pack()
        self.turn_text = self.canvas.create_text(
            100, 30,
            text="Turn: 0",
            font=("Arial", 18, "bold"),
            fill=COLORS["white"]
        )
        self.layout = Layout(graph)
        self.graph_renderer = GraphRenderer(self.canvas, graph, self.layout)
        self.drone_renderer = DroneRenderer(self.canvas, self.layout)

    def draw_graph(self) -> None:
        self.graph_renderer.draw_connections()
        self.graph_renderer.draw_hubs()

    def run_animation(self, simulation: Simulation) -> None:
        simulation_generator = simulation.simulate()

        def next_step() -> None:
            try:
                next(simulation_generator)
                self.drone_renderer.move_drones(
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
        self.drone_renderer.draw_drones(simulation.drones)
        self.run_animation(simulation)
        self.root.mainloop()
