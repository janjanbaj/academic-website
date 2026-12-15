---
title: "GOL"
date: 2025-10-24
---

Toggle the **GOL** switch in the top-right corner of any page to run the cellular automaton overlay across the site.

Rather than standard 2-state Conway's Game of Life alone, the background effect runs a **3-state Cyclic Cellular Automaton** (`update_spirals` in `life.js`), which self-organizes from uniform random noise into rotating spiral waves on a toroidal grid.

```typst
#set text(size: 10.5pt)
#let accent = rgb("#ffa86a")
#let muted = rgb("#b8b5ad")

*Cyclic Cellular Automaton (3-State Spiral Rule)*

Let $G_t in {0, 1, ..., K - 1}^(C times R)$ be the toroidal grid at step $t$ with $K = 3$ states (colors), $C = ceil(W \/ 10)$ columns, and $R = ceil(H \/ 10)$ rows.

For each cell $(i, j)$, its target successor state is $s^* = (G_t[i, j] + 1) mod K$, and its Moore neighborhood count of $s^*$ is:

$ N_t(i, j) = sum_(Delta x in {-1, 0, 1}) sum_(Delta y in {-1, 0, 1}) bb(1)[ G_t[(i + Delta x) mod C, (j + Delta y) mod R] = s^* ] $

where $(Delta x, Delta y) != (0, 0)$. The update rule is:

$ G_(t+1)[i, j] = cases(
  (G_t[i, j] + 1) mod K & "if" N_t(i, j) > 2,
  G_t[i, j] & "otherwise"
) $

#v(6pt)
#line(length: 100%, stroke: 0.5pt + muted)
#v(4pt)

*Pseudo-Algorithm*

#block(
  inset: 8pt,
  stroke: (left: 2pt + accent),
  fill: rgb(255, 255, 255, 10),
  width: 100%,
)[#raw("init G[0..C-1][0..R-1] uniformly at random in {0, 1, 2}
loop every 100ms while GOL switch is ON:
  next <- copy(G)
  for i in 0 .. C-1:
    for j in 0 .. R-1:
      target <- (G[i][j] + 1) mod 3
      count  <- 0
      for dx, dy in {-1, 0, 1} x {-1, 0, 1} \\ {(0, 0)}:
        if G[(i + dx) mod C][(j + dy) mod R] == target:
          count <- count + 1
        if count > 2:
          next[i][j] <- target
          break
  G <- next
  draw(G)", block: true)]
```

_(Note: the standard 2-state Conway's Game of Life transition is also included in `life.js` as `update()`, where dead cells with 3 live neighbors are born and live cells survive with 2 or 3 neighbors.)_
