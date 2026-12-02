# Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2

**Part 1:** a robot walks along a repeating line of waypoints in six colours, and each instruction of its program sends it to the next waypoint of a given colour; find the total distance it travels.

**Part 2:** reorder the program so that every move is as long as possible, always picking the longest move left, and find the new total distance.

There is no visualization for this day, only an idea for one below. Part 2 needs no search: taking the longest move every time means using every red first, then every violet, blue, green, yellow and orange, each colour one step behind the one before, so Rearrange Input only sorts the letters in that order.

<p align="center">
  <img src="media/visualization-idea.webp" alt="Visualization idea: two robots follow a spiral of coloured waypoints, the program as written and the rearranged one, and the second one ends much further out" width="480"><br>
  <em>Visualization idea, not built: made-up program, animated outside Blender</em>
</p>

## Notes

- The "Puzzle Input" node is inside the `_controls` group, as the note in the main tree says. It holds a made-up program, generated with a script written with AI. Paste your own input over it.
- The answers are in the Viewer: P1 and P2.

## Solution

### Day 02

The main tree builds a table of costs, the distance from each colour to each other one, and then adds up the cost of every move, once for the program as written and once for the rearranged program.

![Main tree](media/main-tree.png)

### _controls

`_controls` holds the inputs shared by the other trees: the colour sequence, the sequence twice in a row, and the program and the rearranged program, both with the starting red in front.

![_controls group](media/controls.png)

### Rearrange Input

Rearrange Input counts each colour in the program and writes that many copies of it, in the order red, violet, blue, green, yellow, orange.

![Rearrange Input group](media/rearrange-input.png)

### Compute Cost

Compute Cost makes one point per move, from each letter to the next, reads its cost from the table and adds up all the costs.

![Compute Cost group](media/compute-cost.png)

## Visualization idea

An idea for an animation that shows only real data, made with Python and a made-up program of 18 colours (made with AI, not in Blender).

- The waypoints go round a spiral, one lap every six, so each colour has its own spoke, and the distance along the spiral is the distance travelled.
- At the top the robot follows the program as written (part 1); at the bottom it follows the rearranged program (part 2), one instruction at a time, both at once.
- Each stop is a dot in its colour. On the right, the distance so far and the program, with the current instruction outlined.
- In part 2 the robot keeps landing on the same spoke and goes round whole laps, so it ends much further out.

<p align="center">
  <img src="media/visualization-idea.png" alt="Visualization idea: the end of the animation, part 1 at 53 waypoints and part 2 at 103" width="480"><br>
  <em>The end: 53 waypoints as written, 103 rearranged</em>
</p>
