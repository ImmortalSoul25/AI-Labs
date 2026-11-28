# Agents Laboratory Exercise
## Constructing a Goal-Based Agent Using a Large Language Model

## Task 1 – Understanding the Problem

**1. What is the environment?**  
The environment is the two-dimensional warehouse grid shown in the assignment. It contains a start cell `S`, a goal cell `G`, free cells `.` and shelving/obstacle cells `#`. The vehicle cannot cross obstacles or leave the grid.

**2. What is the goal of the agent?**  
To determine and execute a collision-free path from the current position (initially `S`) to the destination `G`. Since every move has equal cost, the implementation finds a path with the minimum number of moves.

**3. What actions are available?**  
Up, Down, Left and Right. Each action moves the vehicle by exactly one grid square.

**4. What information must the agent maintain?**  
It must maintain the warehouse map, current position, goal position, legal neighbouring cells, visited states, and predecessor information needed to reconstruct the path.

**5. Why is it goal-based rather than simple reflex?**  
A reflex agent chooses an action from the current percept using condition-action rules. This agent has an explicit destination and searches possible future states to construct a plan that reaches it. Its actions are selected with respect to the goal.

**Think About It – If the warehouse becomes twice as large:**  
BFS remains correct for a finite grid with equal-cost moves, but the number of states, runtime and memory use can increase. Larger maps can also make replanning more important if obstacles or the map change. A* with a suitable heuristic, such as Manhattan distance, may explore fewer cells on a larger grid.

## Task 2 – Designing the Agent

| Component | Design |
|---|---|
| Environment | Static two-dimensional warehouse grid |
| Current state | Vehicle position as (row, column) |
| Initial state | Cell marked S |
| Goal | Cell marked G |
| Actions | Up, Down, Left, Right |
| Transition model | Move one cell in the chosen direction |
| Constraints | Remain in the grid and avoid # cells |
| Decision-making | Breadth-First Search |
| Performance measure | Reach G without collision, with minimum moves |

### Agent architecture

The map supplies the start, goal and obstacle locations. The current state and goal are given to the BFS decision-making component. BFS searches legal neighbouring cells and constructs a path. The agent executes the actions in order, updates its current position, and finishes when the goal is reached.

The editable Mermaid diagram is in `agent_design.mmd`.

## Task 3 – Prompt Engineering

### Prompt specification

> Write a well-documented Python program implementing a goal-based agent for the exact warehouse grid in the assignment. Represent the map as a two-dimensional grid, where S is the start, G is the goal, # is an obstacle and . is free space. The vehicle can move one cell Up, Down, Left or Right. It must not leave the grid or enter an obstacle. Choose a suitable search algorithm, find a collision-free path (preferably the shortest path when all moves have equal cost), print the path or a no-path message, explain the algorithm, and include a test that simulates the actions and checks that the goal is reached. Use only the Python standard library.

**1. Did the LLM generate a working program on the first attempt?**  
The implementation ran successfully in the first execution test. It found a route, printed its actions and passed the execution checks. The output was still validated rather than assumed to be correct.

**2. If not, how can the prompt be improved?**  
A correction was not needed for this run. In general, prompts can be improved by supplying the exact map, defining every symbol and permitted action, specifying whether the path should be shortest, requiring handling of the no-path case, and requesting explicit validation of boundaries and obstacle avoidance.

**3. What search algorithm did the LLM choose?**  
Breadth-First Search (BFS). It explores states in increasing order of distance from the start, using a FIFO queue. A predecessor map is used to reconstruct the route once the goal is found.

**4. Why was this algorithm selected?**  
The grid is finite and every action has equal cost. BFS is complete on this finite graph and finds a shortest path in number of moves. It is also straightforward to implement and sufficient for the small warehouse map.

## Implementation and Test Results

Run the program with:

```bash
python warehouse_agent.py
```

The program uses only the Python standard library.

| Check | Result |
|---|---|
| Start position | (1, 1) |
| Goal position | (1, 19) |
| Path found | Yes |
| Number of moves | 20 |
| Final simulated position | (1, 19) |
| Goal reached | True |
| All path cells traversable | True |

The action sequence printed by the program is:
```text
Right -> Right -> Right -> Down -> Right -> Right -> Right
-> Up -> Right -> Right -> Right -> Right -> Right -> Right
-> Right -> Right -> Right -> Right -> Right -> Right
```

### Algorithm complexity

For a grid with R rows and C columns, there are at most R×C states and each state has at most four neighbours. BFS therefore has **O(RC) time** and **O(RC) space** complexity for this grid representation.

## LLM-Assisted Development Reflection

The LLM helped translate the written problem into a search-based program. However, generated code needs to be checked against the requirements. The program was executed on the exact map from the assignment, and the route was validated for legal moves and obstacle avoidance. The planned actions were also simulated to verify that the final state is the goal. This demonstrates that successful execution alone is not enough: testing must confirm that the program solves the intended problem.

## Conclusion

A goal-based warehouse navigation agent was implemented using BFS. It maintains a current state and explicit goal, searches legal actions, and executes a shortest collision-free route. The test found a 20-move path and confirmed that the goal was reached without entering obstacles.
