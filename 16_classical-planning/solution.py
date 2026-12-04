"""Classical planning on Blocks World: BFS, A* and greedy best-first search.

A state is a tuple of stacks, each stack a tuple of blocks written bottom to
top, e.g. (("A", "B", "C"), ("D", "E")). The stacks are kept sorted so that
equivalent arrangements are the same tuple (a canonical form), which lets us
use ordinary sets and dicts to track visited states.
"""

import heapq
from collections import deque


def canonical(stacks):
    """Return the stacks as a sorted tuple, so equivalent states compare equal."""
    return tuple(sorted(stacks))


def moves(state):
    """Return the canonical states reachable from `state` in one move.

    A move takes the top (clear) block of any stack and puts it either on the
    table (only useful if it isn't already alone) or on top of another stack.
    """
    successors = []
    for i, stack in enumerate(state):
        free_block = stack[-1]
        remaining = stack[:-1]  # what is left of the source stack (may be empty)
        other_stacks = state[:i] + state[i + 1:]

        # Move the free block to the table. If it is already alone, that is a no-op.
        if remaining:
            successors.append(canonical(other_stacks + (remaining, (free_block,))))

        # Move the free block onto the top of each other stack in turn
        for j, target in enumerate(other_stacks):
            untouched = other_stacks[:j] + other_stacks[j + 1:]
            new_state = untouched + (target + (free_block,),)
            if remaining:  # don't create an empty stack
                new_state += (remaining,)
            successors.append(canonical(new_state))

    return successors


def facts(state):
    """Return the set of (block, support) facts true in `state`.

    The support is the block directly underneath, or the string "table".
    """
    result = set()
    for stack in state:
        result.add((stack[0], "table"))
        for below, above in zip(stack, stack[1:]):
            result.add((above, below))
    return result


def goal_count(state, goal_facts):
    """Heuristic: the number of goal facts not yet true in `state`.

    Admissible (and consistent): one move changes one block's support, so it
    can make at most one new goal fact true, and costs 1.
    """
    return len(goal_facts - facts(state))


def get_path_from_parents(source, destination, parents):
    """Walk `parents` back from `destination` to `source`.

    Returns (path, length): the list of states from source to destination, and
    the number of moves in it.
    """
    path = [destination]
    current = destination
    while current != source:
        current = parents[current]
        path.append(current)
    path.reverse()
    return path, len(path) - 1


def bfs(start, goal):
    """Breadth-first search. Returns (path, length, expanded_states).

    BFS finds a plan with the fewest moves. `expanded_states` is the set of
    states taken off the queue before the goal was reached.
    """
    queue = deque([start])
    visited = {start}  # states discovered (queued at some point)
    expanded = set()  # states taken off the queue
    parents = {}

    while queue:
        current = queue.popleft()
        expanded.add(current)

        if current == goal:
            break

        for neighbour in moves(current):
            if neighbour not in visited:
                visited.add(neighbour)
                parents[neighbour] = current
                queue.append(neighbour)

    path, length = get_path_from_parents(start, goal, parents)
    return path, length, expanded


def astar_search(start, goal, greedy=False):
    """A* search guided by goal-count. Returns (path, length, expanded_states).

    The priority is f = g + h, with h as the tie-breaker. With greedy=True the
    priority is h alone (greedy best-first), which ignores the cost so far and
    carries no optimality guarantee.
    """
    goal_facts = facts(goal)
    expanded = set()
    parents = {}
    g = {start: 0}  # cheapest known number of moves from the start

    def priority(state):
        h = goal_count(state, goal_facts)
        return (h if greedy else g[state] + h), h

    f_start, h_start = priority(start)
    queue = [(f_start, h_start, start)]

    while queue:
        _, _, current = heapq.heappop(queue)

        # A state can be queued more than once; only expand it the first time
        if current in expanded:
            continue
        expanded.add(current)

        if current == goal:
            break

        for neighbour in moves(current):
            g_new = g[current] + 1
            # Queue the neighbour if it is new or we found a cheaper route to it
            if neighbour not in g or g_new < g[neighbour]:
                parents[neighbour] = current
                g[neighbour] = g_new
                f, h = priority(neighbour)
                heapq.heappush(queue, (f, h, neighbour))

    path, length = get_path_from_parents(start, goal, parents)
    return path, length, expanded


def main():
    start = (("A", "B", "C"), ("D", "E"))
    goal = (("E", "D", "C", "B", "A"),)

    searches = [
        ("BFS", lambda: bfs(start, goal)),
        ("A*", lambda: astar_search(start, goal)),
        ("Greedy best-first", lambda: astar_search(start, goal, greedy=True)),
    ]

    for name, run in searches:
        path, length, expanded = run()
        print(f"### {name}")
        print(f"length of path: {length}\nexpanded nodes: {len(expanded)}\n")


if __name__ == "__main__":
    main()
