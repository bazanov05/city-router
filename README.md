# Graph Analysis and Routing Tool

A Python-based toolkit for graph analysis, enabling shortest path calculations and Minimum Spanning Tree (MST) generation based on dynamic, time-dependent edge weights.

---

## Project Structure

| Module | Description |
|---|---|
| `algorithm.py` | Implements **Dijkstra's algorithm** for shortest path and **Kruskal's algorithm** for MST/Forest computation |
| `graph.py` | Contains the `Graph` class — an undirected, weighted graph using an adjacency list with time-dependent edge weights |
| `time_of_day.py` | Defines a `TimeOfDay` enum (morning, afternoon, evening, night); night-time travel is auto-calculated as 75% of afternoon time |
| `loader.py` | Provides `GraphLoader` with a static method to parse graph data from CSV files |
| `union_find.py` | Implements a disjoint-set (Union-Find) structure with path compression and rank-based union, used by Kruskal's to prevent cycles |
| `benchmark.py` | Benchmarks Kruskal's algorithm across multiple datasets and time periods; outputs a bar chart (`kruskal_benchmark.png`) with a logarithmic scale |

---

## Usage

### Loading Data

```python
from loader import GraphLoader

graph = GraphLoader.load_from_csv("city_small.csv")
```

The CSV must contain columns for source node, destination node, and travel times for each time period.

---

### Finding the Shortest Path (Dijkstra)

```python
from algorithm import Dijkstra
from time_of_day import TimeOfDay

dijkstra = Dijkstra(graph)
travel_time, path = dijkstra.find_shortest_path("A", "B", TimeOfDay.MORNING)

print(f"Travel time: {travel_time}")
print(f"Path: {path}")
```

Returns a tuple of `(total_travel_time, [list_of_nodes])`.

---

### Finding the Minimum Spanning Tree (Kruskal)

```python
from algorithm import Kruskal
from time_of_day import TimeOfDay

kruskal = Kruskal(graph)
mst_edges = kruskal.find_mst(TimeOfDay.AFTERNOON)

for edge in mst_edges:
    print(edge)
```

Returns a list of tuples representing the optimal edges in the MST.

---

### Running Benchmarks

Execute `benchmark.py` directly to analyze the predefined datasets:

```bash
python benchmark.py
```

This benchmarks `city_small.csv`, `city_mid.csv`, and `city_big.csv` across all time periods and saves the performance plot as `kruskal_benchmark.png`.

---

## CSV Format

The input CSV must include the following columns:

| Column | Description |
|---|---|
| `source` | Source node identifier |
| `destination` | Destination node identifier |
| `morning` | Travel time during morning |
| `afternoon` | Travel time during afternoon |
| `evening` | Travel time during evening |

> **Note:** Night-time travel is computed automatically as 75% of the afternoon value — no column required.

---

## Time Periods

| Period | Notes |
|---|---|
| `TimeOfDay.MORNING` | Morning travel times |
| `TimeOfDay.AFTERNOON` | Afternoon travel times |
| `TimeOfDay.EVENING` | Evening travel times |
| `TimeOfDay.NIGHT` | Auto-calculated as 75% of afternoon |
