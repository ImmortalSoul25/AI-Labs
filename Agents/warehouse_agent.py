"""
Goal-based warehouse navigation agent.

The warehouse is a known, static grid. The agent uses Breadth-First Search
(BFS) to find a shortest collision-free path when every move has equal cost.
Only Up, Down, Left, and Right moves are allowed.
"""

from collections import deque
from typing import Dict, List, Optional, Tuple

Position = Tuple[int, int]

WAREHOUSE_MAP = [
    "#####################",
    "#S....#............G#",
    "#.##....##########..#",
    "#....##.............#",
    "#.######.###.#.###..#",
    "#........#..........#",
    "#####################",
]

ACTIONS: Dict[str, Position] = {
    "Up": (-1, 0),
    "Down": (1, 0),
    "Left": (0, -1),
    "Right": (0, 1),
}


class WarehouseAgent:
    """A goal-based agent that plans a path through a grid warehouse."""

    def __init__(self, grid: List[str]) -> None:
        if not grid or any(len(row) != len(grid[0]) for row in grid):
            raise ValueError("The warehouse map must be a non-empty rectangle.")

        self.grid = [list(row) for row in grid]
        self.rows = len(self.grid)
        self.cols = len(self.grid[0])
        self.start = self._find_unique_marker("S")
        self.goal = self._find_unique_marker("G")
        self.current_state = self.start
        self.path: List[Position] = []
        self.actions: List[str] = []

    def _find_unique_marker(self, marker: str) -> Position:
        locations = [
            (r, c)
            for r in range(self.rows)
            for c in range(self.cols)
            if self.grid[r][c] == marker
        ]
        if len(locations) != 1:
            raise ValueError(f"Map must contain exactly one {marker!r}.")
        return locations[0]

    def is_valid(self, position: Position) -> bool:
        """Return True if a position is inside the map and is not an obstacle."""
        r, c = position
        return (
            0 <= r < self.rows
            and 0 <= c < self.cols
            and self.grid[r][c] != "#"
        )

    def get_successors(self, state: Position):
        """Return valid (action, next_state) pairs from the current state."""
        r, c = state
        for action, (dr, dc) in ACTIONS.items():
            next_state = (r + dr, c + dc)
            if self.is_valid(next_state):
                yield action, next_state

    def plan_path(self) -> Optional[List[Position]]:
        """
        Find a shortest path using BFS.

        BFS explores states in increasing order of path length. Since every
        action has equal cost, the first time the goal is reached gives a
        shortest path. A visited/parent map prevents repeated exploration.
        """
        frontier = deque([self.start])
        parent: Dict[Position, Optional[Position]] = {self.start: None}
        action_used: Dict[Position, str] = {}

        while frontier:
            state = frontier.popleft()

            if state == self.goal:
                break

            for action, next_state in self.get_successors(state):
                if next_state not in parent:
                    parent[next_state] = state
                    action_used[next_state] = action
                    frontier.append(next_state)

        if self.goal not in parent:
            self.path = []
            self.actions = []
            return None

        reverse_path = []
        reverse_actions = []
        state = self.goal

        while state is not None:
            reverse_path.append(state)
            previous = parent[state]
            if previous is not None:
                reverse_actions.append(action_used[state])
            state = previous

        self.path = list(reversed(reverse_path))
        self.actions = list(reversed(reverse_actions))
        return self.path

    def execute_plan(self) -> bool:
        """Simulate execution of the planned actions, checking each move."""
        if not self.path:
            if self.plan_path() is None:
                return False

        self.current_state = self.start
        for action in self.actions:
            dr, dc = ACTIONS[action]
            next_state = (
                self.current_state[0] + dr,
                self.current_state[1] + dc,
            )
            if not self.is_valid(next_state):
                raise RuntimeError("Planned action would collide with an obstacle.")
            self.current_state = next_state

        return self.current_state == self.goal

    def render(self, show_path: bool = True) -> str:
        """Return a printable map, marking intermediate path cells with '*'."""
        display = [row[:] for row in self.grid]
        if show_path and self.path:
            for r, c in self.path[1:-1]:
                display[r][c] = "*"
        return "\n".join("".join(row) for row in display)


def main() -> None:
    agent = WarehouseAgent(WAREHOUSE_MAP)
    path = agent.plan_path()

    print("WAREHOUSE MAP")
    print("\n".join(WAREHOUSE_MAP))
    print("\nSEARCH ALGORITHM: Breadth-First Search (BFS)")
    print("Reason: all moves have equal cost; BFS finds a shortest path.")

    if path is None:
        print("\nNo collision-free path exists from S to G.")
        return

    print("\nPATH FOUND")
    print("Number of moves:", len(agent.actions))
    print("Action sequence:", " -> ".join(agent.actions))
    print("Grid coordinates:", path)
    print("\nMAP WITH PATH (*):")
    print(agent.render())

    reached_goal = agent.execute_plan()
    print("\nEXECUTION TEST")
    print("Final position:", agent.current_state)
    print("Goal reached:", reached_goal)
    print("Collision-free:", all(agent.is_valid(p) for p in path))


if __name__ == "__main__":
    main()
