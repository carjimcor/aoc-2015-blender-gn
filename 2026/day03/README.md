# Day 3: Foggy Forest

https://adventofcode.com/2026/day/3

**Part 1:** in a square map of trees, count the squares with sides along the grid that have a tree at each corner.

**Part 2:** count every such square, tilted ones included.

Every pair of trees is a possible side of a square. Turning that side a quarter turn gives the other two corners, and looking them up in the grid by index says if they are trees, so the file never searches for squares. Part 2 takes about 0.1 s.

<p align="center">
  <img src="media/animation-p1.webp" alt="Part 1 animation: dashed squares with sides along the grid appear over the tree map, from the smallest to the largest" width="480"><br>
  <em>Part 1</em>
</p>

<p align="center">
  <img src="media/animation-p2.webp" alt="Part 2 animation: dashed squares, many of them tilted, appear over the tree map, from the smallest to the largest" width="480"><br>
  <em>Part 2</em>
</p>

## Notes

- The "Puzzle Input" node holds a made-up map, not mine, with about as many squares as a real input. It was generated with a script written with AI, and the animations use it. Paste your own input over it.
- Pick the part in the P1/P2 menu of Is Square, in the main tree. The answer is in the Viewer.
- The squares are drawn by a simulation zone: play the animation from frame 1, or bake the Bake node at the end of the main tree first. The file is committed without a bake.
- Square to Tube uses Curve to Tube, and Build Grid uses Edge Length, both from Blender's Essentials assets.

## Solution

### Day 3

The main tree builds the grid, makes one point per tree, then one point per pair of trees, and keeps the pairs that are the side of a square. The number of points left is the answer.

![Main tree](media/main-tree.png)

### Build Grid

Build Grid makes one face per cell of the map, marks the faces that hold a tree and gives the size of the map.

![Build Grid group](media/build-grid.png)

### Tree Points

Tree Points makes one point per tree, with its row and column.

![Tree Points group](media/tree-points.png)

### Tree Pairs

Tree Pairs copies each tree once for every tree after it, so each pair appears once, and stores the step from the first tree to the second (`row_delta`, `col_delta`).

![Tree Pairs group](media/tree-pairs.png)

### Is Square

Is Square turns that step a quarter turn to find the other two corners, checks that they are inside the grid and hold a tree, and keeps each square once. In part 1 it keeps only the squares with a horizontal side.

![Is Square group](media/is-square.png)

## Visualization

### Draw Squares

Draw Squares places one square per pair, turned and scaled so that one side goes from the first tree to the second.

![Draw Squares group](media/draw-squares.png)

### Run Simulation

Run Simulation shows the squares from the smallest to the largest over the animation, and fades each one after it appears.

![Run Simulation group](media/run-simulation.png)

### Square to Tube

Square to Tube turns the edges of each square into dashed tubes and passes on how faded the square is.

![Square to Tube group](media/square-to-tube.png)

## Materials

### Tree Grid

A dirt colour with a green dot on every cell that holds a tree.

![Tree Grid material](media/material-tree-grid.png)

### Squares

The newest squares are magenta, older ones turn yellow and fade out.

![Squares material](media/material-squares.png)
