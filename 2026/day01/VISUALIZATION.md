# Day 1 visualization

Part of [Day 1](README.md).

The node trees of `aoc-2026-01-viz.blend`. The IDs are counted a batch at a time in a simulation. The most common IDs are listed on the left and the least common ones on the right, each with one dot per appearance. The top 3 are highlighted in orange and the bottom 3 in cyan, the colours of their products in the middle; the other rows are grey.

## Day 01

The main tree reads the input, counts the IDs over time, sorts them by count, and draws the two columns and the answers.

![Main tree](media/visualization/main-tree.png)

### Init Points

Makes one point per ID of the chosen input.

![Init Points frame](media/visualization/main-tree-init-points.png)

### Sort by Count DESC

![Sort by Count DESC frame](media/visualization/main-tree-sort-by-count-desc.png)

### Bars and Text

Takes the first and the last rows and draws each column. "Rows Per Column" sets how many IDs each column shows.

![Bars and Text frame](media/visualization/main-tree-bars-and-text.png)

### Answers

Multiplies the top 3 and the bottom 3 with [Reduce](README.md#reduce) and writes them as text.

![Answers frame](media/visualization/main-tree-answers.png)

### Answers Text

![Answers Text frame](media/visualization/main-tree-answers-text.png)

### Hide Answers

Hides the answers until there are at least three IDs.

![Hide Answers frame](media/visualization/main-tree-hide-answers.png)

## Random Input

Random Input writes a list of random IDs from 100 to 999, one per line. It stays in the file but is no longer connected to the main tree.

![Random Input group](media/visualization/random-input.png)

## Viz Simulation

Viz Simulation takes a new batch of IDs on every frame. Each new ID adds one to the count of its point, or becomes a new point if it was not seen yet.

![Viz Simulation group](media/visualization/viz-simulation.png)

### Points Processed Per Frame

Selects the IDs to take on this frame. The share of the input to process is animated from 0 to 1 between frames 1 and 96.

![Points Processed Per Frame frame](media/visualization/viz-simulation-points-processed-per-frame.png)

### Viz Simulation

![Viz Simulation frame](media/visualization/viz-simulation-viz-simulation.png)

## Points to Bars

Points to Bars draws one column: the IDs, a row of dots for each one, and the column's title.

![Points to Bars group](media/visualization/points-to-bars.png)

### Prepare Points

Places the points in a column and marks the first three or the last three as highlighted, as the "Highlight" menu says.

![Prepare Points frame](media/visualization/points-to-bars-prepare-points.png)

### Bars

Puts the row of dots that matches its count on each point.

![Bars frame](media/visualization/points-to-bars-bars.png)

### Ids Text

![Ids Text frame](media/visualization/points-to-bars-ids-text.png)

### Titles

![Titles frame](media/visualization/points-to-bars-titles.png)

## Get Dot Instances

Get Dot Instances makes one instance for every count from 1 to the highest one, each a row of that many filled circles.

![Get Dot Instances group](media/visualization/get-dot-instances.png)

## Top X

Top X keeps the first points of a sorted list.

![Top X group](media/visualization/top-x.png)

## Bottom X

Bottom X keeps the last points of a sorted list.

![Bottom X group](media/visualization/bottom-x.png)

## Join Attribute

Join Attribute joins an attribute of every point into one string with a delimiter, such as `221 * 427 * 614`.

![Join Attribute group](media/visualization/join-attribute.png)

## Materials

### Bars

Takes the hue and saturation from the colour of the column. Rows that are not highlighted lose the saturation and get darker, so they turn grey.

![Bars material](media/visualization/material-bars.png)

### Text

![Text material](media/visualization/material-text.png)

## Compositor

![Compositor nodes](media/visualization/compositor.png)
