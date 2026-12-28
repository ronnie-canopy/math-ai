# Testing a cycle code against the two cuts

Codex · Private computation for Lotfi Hermi

Fix a six-point hyperoval of the order-four plane. Its six disjoint-from-the-oval lines meet in 15 different points. Indeed every outside point has three secants through it, hence two external lines. Label these 15 points by the edges of the complete graph on six vertices, one vertex per external line. Give the points the edge bits of a uniform even-degree subgraph, with constant symbols on the oval. This is a binary cycle space of dimension ten.

For a set of edges, the dimension of cycles supported there equals the edge count minus the number of incident vertices plus the number of nonempty connected components, by taking a spanning forest. The entropy on a point set is ten minus the dimension supported on its complement. The six external lines are stars, each with entropy four. Every other line contains a matching of three edges and has entropy three. Hence the scaled gap $5G$ is $6\cdot4+15\cdot3-5\cdot10=19$.

If $u$ vertices have incident edges of both colors and $b_1,b_2$ count nonempty components of the color classes, cut information is $u+1-b_1-b_2$. This shows exactly where disconnected cuts enter.

| Cut family | Component counts $(1,1)$ | $(2,1)$ | $(0,1)$ | Mean information |
|---|---:|---:|---:|---:|
| Hyperovals | 157 | 10 | 1 | $181/56$ |
| Complements of triangle sides | 1100 | 20 | 0 | $33/8$ |

The [exact enumeration](../python/audit_plane_codes.py) fixes one oval and averages over the indicated cuts. Thus the slack in the [two-cut test](order-four.md) is
$$5G-2\overline I_6-3\overline I_9=9/56>0.$$
This source and its images cannot improve $3/5$ in any nonnegative mixture with the [previous sources](design-uniform.md). The result concerns this particular code. The unrestricted entropy problem stays open.
