# Agents – Goal-Based Warehouse Navigation

Solution for the **Agents: Laboratory Exercise – Constructing a Goal-Based Agent using a Large Language Model**.

## Files
- `warehouse_agent.py` – Python implementation using Breadth-First Search (BFS).
- `report.md` – answers to Tasks 1–3, agent design, prompt engineering, algorithm explanation, test results and LLM reflection.
- `agent_design.mmd` – Mermaid source for the goal-based agent block diagram.

## Requirements
- Python 3.x
- No third-party packages (standard library only)

## Run
From this folder:

```bash
python warehouse_agent.py
```

The program prints the warehouse map, BFS action sequence, path marked with `*`, and an execution check confirming whether the goal was reached without collisions.
