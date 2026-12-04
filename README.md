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

Assumes a non-empty rectangular grid. No diagonal moves, dynamic obstacles or robot footprint modeling. Runtime validation is not yet recorded. Header graphics illustrate concepts, not measured outputs.

## Next steps

Add reproducible tests, measured performance and an independently reviewed demonstration before claiming production readiness.

---

[JVP / Engineering portfolio](https://github.com/JVP11)
