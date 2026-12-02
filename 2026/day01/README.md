# Day 1: Dusty Shed

https://adventofcode.com/2026/day/1

**Part 1:** find the three IDs that appear most often in a list of IDs and multiply them.

**Part 2:** do the same with the three IDs that appear least often.

There are two files. `aoc-2026-01.blend` only computes the answers with a few nodes. `aoc-2026-01-viz.blend` is the visualization, and it shows the answers too: the IDs are counted a batch at a time, the most common ones are listed on the left and the least common ones on the right, each with one dot per appearance, while the products of the top 3 and bottom 3 update in the middle. The visualization has its own page, [VISUALIZATION.md](VISUALIZATION.md).

<p align="center">
  <img src="media/animation.webp" alt="Day 1 animation: two columns of IDs with one dot per appearance, and the top 3 and bottom 3 products in the middle" width="480">
</p>

Fonts: IBM Plex Mono, SIL Open Font License 1.1 ([license](../../fonts/IBMPlexMono-LICENSE.txt)).

## Notes

- The "Puzzle Input" node of both files holds a made-up input, not mine. It was generated with a script written with AI, with three clear most common and three clear least common IDs, and the animation uses it. Paste your own input over it.
- In `aoc-2026-01.blend` the answers are in the Viewer.
- In `aoc-2026-01-viz.blend`, the "Input" menu of the modifier chooses between the "Puzzle Input" node (Custom) and a random list (Random), with its "Count" and "Seed". The counting runs in a simulation zone: play the animation from frame 1.

## Solution

### Day 01

The main tree makes one point per ID, counts how many times each ID appears, keeps one point per ID, sorts them by count and takes the first three and the last three.

![Main tree](media/main-tree.png)

### Reduce

Reduce combines an attribute of every point with a closure, starting from a given value. The main tree uses it with a closure that multiplies.

![Reduce group](media/reduce.png)

## Visualization

The node trees of `aoc-2026-01-viz.blend` are described in [VISUALIZATION.md](VISUALIZATION.md).
