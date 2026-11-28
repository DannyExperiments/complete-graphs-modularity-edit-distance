# Editing a complete graph into two communities

[Watch the animation](edits.gif) or [download the interactive explorer](explorer.zip). Unzip the archive and open `explorer.html` in a browser. The HTML runs offline. Move the edits slider from zero to four. Drag the graph or use the view-angle slider to rotate it.

The two colored triangles are the sides of one fixed cut of the complete graph on six vertices. Each has three internal edges. With nine crossing edges its partition score is −1/10. Removing the three matching edges A1–B1, A2–B2 and A3–B3 takes the score to zero. Deleting A1–B2 as well leaves five crossing edges and raises it to 1/22. A positive partition score certifies positive graph modularity.

The example displays a four-edit witness. The known complete-graph lower bound proves optimality. The [full proof](../PROOF.md) establishes the edit bound for arbitrary graphs.

The [Pillow rendering script](render.py) reads its graph configuration from the [standalone explorer](explorer.html) and regenerates the GIF and ZIP.
