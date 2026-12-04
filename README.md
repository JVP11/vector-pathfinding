![VECTOR — A* PATH PLANNING](assets/header.svg)

# VECTOR

A four-connected binary-grid path planner with Manhattan-distance heuristic and priority-queue frontier. Returns a shortest path for a valid reachable start and goal.

**Stack:** Python / heapq · **Stage:** Educational prototype · **Origin:** AI-assisted engineering lab

## Architecture

```text
Grid → A* search → path
```

## Quick start

```bash
git clone https://github.com/JVP11/vector-pathfinding.git
cd vector-pathfinding
```

```bash
python vector.py
```

## Expected behavior

Grid cells with value 0 are free; cells with value 1 are obstacles. Coordinates use (row, column). No path returns None.

## Constraints & validation

Assumes a non-empty rectangular grid. No diagonal moves, dynamic obstacles or robot footprint modeling. See the verification section for automated checks; full runtime validation is not recorded. Header graphics illustrate concepts, not measured outputs.

## Verification

[![Verify](https://github.com/JVP11/vector-pathfinding/actions/workflows/verify.yml/badge.svg)](https://github.com/JVP11/vector-pathfinding/actions/workflows/verify.yml)

Shortest path, unreachable goal, invalid goal and same-cell cases.

Run locally: `python -m unittest discover -v`.

## Interactive planning lab

Open `index.html` in a browser. Toggle obstacle cells, choose A*, Dijkstra or BFS, and compare path length, expanded cells and measured browser runtime. The browser uses an independent JavaScript implementation on a uniform-cost grid; Python A* tests do not validate the browser algorithms. Dijkstra and BFS have equivalent path costs on this grid.

## Next steps

Add measured performance and an independently reviewed demonstration before claiming production readiness.

---

[JVP / Engineering portfolio](https://github.com/JVP11)

## Reproducible benchmark

Run `python benchmark.py --size 60 --cases 20 --seed 42`. A seeded obstacle-grid workload compares A* with an independent BFS reference, validates shortest-path cost agreement and reports platform, reachable case count and median wall time. `python -m unittest discover -v` includes a small benchmark regression. Results depend on the machine; no fixed speedup is claimed.
