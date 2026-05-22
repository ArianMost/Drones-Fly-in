# Drones-Fly-in

A drone traffic simulation system built with Python and Tkinter.

## Description
The project simulates autonomous drones navigating through a network of hubs while respecting:

* hub occupancy limits
* connection capacities
* restricted zones
* dynamic rerouting
* shortest-path routing

The simulation includes a real-time graphical visualization using Tkinter.

---

# Features

## Graph-Based Navigation

The environment is modeled as a graph:

* hubs = nodes
* connections = edges

Each hub may contain additional constraints such as:

* maximum drone occupancy
* restricted zones
* colors/types

---

## BFS Shortest Path Routing

The simulator uses Breadth-First Search (BFS) to:

* find shortest paths
* discover multiple shortest routes
* distribute drones efficiently

Complexity:

```txt
O(V + E)
```

---

## DFS Dynamic Rerouting

When congestion occurs, drones dynamically reroute using Depth-First Search (DFS).

DFS is used to:

* avoid blocked hubs
* escape congestion
* discover alternative viable routes

Complexity:

```txt
O(V + E)
```

---

## Simulation Constraints

The simulator enforces:

### Hub Occupancy

Each hub can limit how many drones may occupy it simultaneously.

Example:

```txt
max_drones=2
```

---

### Connection Capacity

Connections may restrict traffic flow.

Example:

```txt
max_link_capacity=1
```

---

### Restricted Zones

Restricted hubs force drones to wait additional turns.

Example:

```txt
zone=restricted
```

---

# Visualization

The project includes a Tkinter-based real-time visualization.

Features:

* graph rendering
* drone movement animation
* hub coloring
* turn counter
* dynamic scaling
* support for arbitrary map layouts
* dead-end detection visualization

Hub colors:

| Type       | Color      |
| ---------- | ---------- |
| Start      | Green      |
| Goal       | Red        |
| Normal     | Light Blue |
| Restricted | Orange     |
| Priority   | Purple     |
| Dead End   | Gray       |

---

# Map Format

Example map:

```txt
nb_drones: 3

start_hub: start 0 0

hub: A 1 0 max_drones=1
hub: B 1 1 zone=restricted

end_hub: goal 2 0

connection: start-A max_link_capacity=1
connection: A-goal max_link_capacity=1
connection: start-B
connection: B-goal
```

---

# Running The Project

## Requirements

* Python 3.10+
* Tkinter (Visualization Library)
* mypy (type checking)
* flake8 (linting)

---

## Run Simulation

```bash
python3 main.py "path/to/map"
```

Example:

```bash
python3 main.py "maps/hard/03_ultimate_challenge.txt"
```
or

```bash
make install
make run
```
And there are some maps to try:
"maps/easy/01_linear_path.txt"
"maps/easy/02_simple_fork.txt"
"maps/easy/03_basic_capacity.txt"
"maps/medium/01_dead_end_trap.txt"
"maps/medium/02_circular_loop.txt"
"maps/medium/03_priority_puzzle.txt"
"maps/hard/01_maze_nightmare.txt"
"maps/hard/02_capacity_hell.txt"
"maps/hard/03_ultimate_challenge.txt"
"maps/challenger/01_the_impossible_dream.txt"

---

# Simulation Workflow

1. Parse map file
2. Build graph structure
3. Compute shortest paths using BFS
4. Initialize drones
5. Simulate turns
6. Detect congestion
7. Reroute drones using DFS
8. Visualize movement in real time

---

# Algorithms Used

| Algorithm          | Purpose                   |
| ------------------ | ------------------------- |
| BFS                | Shortest-path discovery   |
| Multi-Path BFS     | Multiple shortest routes  |
| Greedy Scheduling  | Turn-based drone movement |
| Dead-End Detection | Identify unreachable hubs |

---

# Example Output

Console:

```txt
Turn 1:
D1-A D2-B

Turn 2:Turn 1:

D1-goal D2-C

Turn 3:
D2-goal
```

---

# Future Improvements

Possible future upgrades:

* weighted routing
* congestion-aware scoring
* smooth interpolation animation
* pause/resume controls
* step-by-step simulation mode
* statistics dashboard
* smarter rerouting heuristics

---

# Technologies Used

* Python
* Tkinter
