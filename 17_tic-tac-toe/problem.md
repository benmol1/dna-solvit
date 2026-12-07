# Minimax — Tic-Tac-Toe

## Problem
- Represent a board (a 9-character string works well) with helpers: winner detection, legal moves.

 - Implement plain minimax returning +1 / 0 / −1 (X wins / draw / O wins) under perfect play. What does it say about the empty board?

 - Add memoisation keyed on position. How many distinct positions get evaluated?

 - Implement alpha-beta pruning (no memo) and count leaf evaluations with and without it. What's your pruning ratio?

 - Wire it into a playable loop and try to beat it. Then have it play itself and print the game.

## Tutor instruction:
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
Perfect play from the empty board is a draw. Distinct reachable positions: 5,478 (the next player is determined by the counts of Xs and Os on every legal board). Alpha-beta should cut leaf evaluations by well over 10×; your exact ratio depends on move ordering, which is itself a lesson.

## Extension
Scale to Connect Four on a 5×4 board with depth-limited search and a heuristic evaluation function (e.g. Count open three-in-a-rows). Feel the trade-off every chess engine lives with: search depth versus evaluation quality.

## Context
Why it matters

Minimax chooses a move while assuming the opponent will answer as well as possible. Your turns take the best available value; the opponent’s turns take the worst. Tic-tac-toe is small enough to solve fully, so you can see memoisation and pruning without hiding behind a large game engine.

Where it came from

John von Neumann proved the minimax theorem for two-player zero-sum games in 1928, helping to turn game theory into a mathematical field. Early computer scientists soon used the same idea for chess and checkers. Alpha-beta pruning was then discovered independently by several groups, a sign that the saving is both powerful and natural once you stare at a game tree long enough. The Computer History Museum shows how the ideas entered computer chess.