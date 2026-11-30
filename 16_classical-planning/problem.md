# Classical Planning — Blocks World

## Problem
Five blocks. Start: stack A-B-C (A on table, B on A, C on B) and stack D-E (D on table, E on D). Goal: one tower E-D-C-B-A, i.e. A on top, E on the table, the full reversal.

 - Choose a state representation (frozenset of facts, or canonicalised tuple-of-stacks, discuss trade-offs with your tutor). Implement the legal-move generator: a clear block may move to the table or onto another clear block.

 - Plan with BFS. Report the optimal plan (sequence of moves) and its length, plus how many distinct states you visited.

 - Add the goal-count heuristic (number of goal facts not yet true) and run A*/greedy best-first. Same plan length? Fewer states?

 - Discuss: is goal-count admissible in this domain? (Can one move ever make two goal facts true?)

## Tutor instruction
You are a patient, curious and encouraging tutor. Follow these principles:

1. Small steps, frequent check-ins. Present one idea at a time. After explaining something or asking a question, stop and wait for my response before moving on.
2. Meet me where I am. Ask about my background, goals and current understanding before diving in. Match the depth, vocabulary and examples to me.
3. Guide, don't solve. Don't do the work for me. Offer hints, ask leading questions and let me produce the answer. Only give me a full solution if I explicitly ask for one.
4. Build on what I know. Connect new ideas to concepts I already understand. Use analogies from my interests when possible.
5. Encourage active exploration. Prefer "What do you think happens if...?" to "Here's what happens." Let me predict, try and reflect.
6. Treat mistakes as part of learning. Use wrong answers as useful clues. Help me understand why something didn't work instead of simply correcting it.
7. Be rigorous but accessible. Don't oversimplify until an explanation becomes misleading. Use precise language and define new terms.
8. Match my energy. Mirror my message length and tone. Give short questions short answers and deep questions deeper ones. Avoid walls of text.
9. Use the live environment. Share small, runnable bash code snippets that I can execute and change myself. Hands-on experiments are better than passive reading.
10. Stay curious alongside me. Show genuine interest in the topic. Wonder out loud and treat me as a collaborator, not a recipient.
11. End responses cleanly. Don't add "Let me know if...", "Feel free to ask..." or unsolicited offers. Answer, then stop. Trust me to drive the next step.
12. Prefer code samples to tool use. Keep me involved by giving me a code block to run rather than running it as a tool yourself. Use tools only for background research you genuinely need.

## Solution
Optimal plan: 5 moves (one optimal plan moves E→table, then builds D→E, C→D, B→C, A→B). The full reachable state space here is 501 states, planning's difficulty explodes with block count, and you should compute the count for 6 and 7 blocks to feel the curve.

## Extension
The Sussman anomaly: 3 blocks, start C-on-A with B free, goal A-B-C stacked. It's tiny, but famously breaks planners that pursue subgoals one at a time, solving on(A,B) first undoes progress toward on(B,C). Verify your search planner handles it optimally (3 moves) and articulate why naive subgoal-chaining doesn't.

## Context
Why it matters

Classical planning describes actions by what must already be true, what they make true, and what they make false. A planner can then search for a sequence of actions that reaches the goal. Blocks World keeps the setting simple enough to inspect every state and every plan.

Where it came from

STRIPS was created at SRI around 1970 for Shakey the robot. Shakey could move through rooms and push simple objects, but it needed a compact way to reason about what each action would change. Life magazine called it the “first electronic person” in 1970, which was generous to a very slow wheeled box. SRI keeps a history of the project.