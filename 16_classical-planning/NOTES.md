# Classical Planning (Blocks World): Notes

**Setup:** five blocks. Start: stacks A-B-C (A on the table) and D-E. Goal: one tower E-D-C-B-A. The aim is to find a shortest sequence of moves with search, then see how much a heuristic helps.

## State representation

I used a **tuple of stacks**, each stack a tuple written bottom to top: `(("A","B","C"), ("D","E"))`. The alternative is a set of facts such as `on(B, A)`. The tuple form is concise, and the legal moves are read straight off it: a block is clear exactly when it is the top of a stack, i.e. `stack[-1]`.

**Canonical form.** The order of the stacks means nothing, but tuples compare in order, so `(("A","B","C"), ("D","E"))` and `(("D","E"), ("A","B","C"))` are different tuples for the same arrangement. In a visited set that double-counts states. The fix is to put every state in a standard form before storing it: `tuple(sorted(stacks))`. Order *within* a stack does matter (it says what rests on what), so only the outer tuple is sorted. This is cheaper than a custom "have I seen this?" function that compares against every visited state.

## Move generator

A clear block can move to the table or onto another stack. Things I had to get right:

- **Never create an empty stack.** If the source stack had one block, nothing is left behind.
- **Moving a lone block to the table is a no-op** and must not be generated, or it produces a duplicate of the current state.
- **Flat tuples.** `other_stacks` is already a tuple of stacks, so join with `other_stacks + (new_stack,)`. Putting it inside another tuple nests it a level too deep.
- **One-element tuples need a comma:** `(free_block,)`. The comma makes the tuple, not the parentheses. `tuple("AB")` would also split a multi-character name.
- **Sanity check:** from the start state there are 4 moves (C to the table, C onto E, E to the table, E onto C). I first guessed 3 and was wrong.

## BFS

Same loop as the word ladder, except that nothing gives you the graph: neighbours come from `moves`. A `parents` dict (`neighbour -> current`, set when first discovered) lets you walk back from the goal to rebuild the plan.

**The goal bug.** My first run expanded all **501** states, which is the whole reachable state space. The goal was written `(("E","D","C","B","A"))`, which is just a tuple of five strings because the outer parentheses don't make a tuple. `moves` produces a tuple *of stacks*, so the goal needed a trailing comma, `(("E","D","C","B","A"),)`. The goal test never matched and BFS ran out of states. Exhausting the queue and getting exactly the known state-space size was the clue.

**Optimal plan (5 moves):** E to the table, D onto E, C onto D, B onto C, A onto B. C never goes to the table. BFS guarantees fewest moves, so 5 is optimal.

**Expanded vs visited.** Expanded = popped off the queue (350). Visited = discovered, i.e. added to the queue (460). Every expanded state was discovered first, so expanded is a subset of visited. The difference, 110, is the states still waiting in the queue when BFS stopped (`len(visited) - len(expanded) == len(queue)`, because the goal is popped before the `break`). Report either, but say which.

## Goal-count heuristic

Goal facts are `(block, support)` pairs: `E on table`, `D on E`, `C on D`, `B on C`, `A on B`. `h(state)` is the number of goal facts not yet true. At the start `h = 5`, since none of them hold.

Along the optimal plan `h` goes 5, 4, 3, 2, 1, 0, dropping by exactly one each move. Moving C to the table leaves `h` at 5, so the heuristic correctly gives that move no credit.

## A* and greedy best-first

The priority is `f = g + h` for A* (`g` = moves so far) and `h` alone for greedy. `heapq` entries are `(f, h, state)`.

| method | plan length | expanded |
|---|---|---|
| BFS | 5 | 350 |
| A* | 5 | 9 |
| greedy | 5 | 16 |

- The minimum possible is 6 expansions (the 6 states on the optimal path). A* did 9, the extra 3 coming from states tied on `f`.
- Greedy was **worse** than A* here, which was a surprise. It ignores `g`, so among states tied on `h` it can't tell a state one move from the start from one many moves away.
- **Tie-breaking.** When `f` and `h` tie, `heapq` compares the next tuple element, the state, so ties break by comparing the tuples element by element (alphabetical here). It is not insertion order. Renaming the blocks could therefore change the expansion count.
- Greedy found an optimal plan on this instance, but it has no guarantee of doing so.

## Is goal-count admissible?

A heuristic is **admissible** if it never overestimates: `h(n) <= h*(n)`, where `h*` is the true number of moves to the goal.

Yes. A move changes the support of exactly one block, so it can make at most one new goal fact true. Going from `h = n` to `h = 0` therefore takes at least `n` moves. A move can also make facts false, which only raises `h`; that makes the heuristic less informative but doesn't break the bound.

It is also **consistent**: each move costs 1 and lowers `h` by at most 1, so `h(n) <= 1 + h(n')` for every neighbour `n'`. Consistency is what makes it safe for A* to close a state the first time it's expanded and never reopen it.

Goal-count is not *tight* in general. A block can sit on something that must be moved first (a block under a tower that has to come off), so `h*` can be larger than `h`.

## Next

1. Count the reachable states for 6 and 7 blocks to see how fast the space grows (501 for 5).
2. Extension: the Sussman anomaly (3 blocks, C on A with B free, goal A-B-C stacked). Check the planner finds 3 moves, and explain why solving one subgoal at a time fails: building `on(A,B)` first has to be undone to reach `on(B,C)`.
