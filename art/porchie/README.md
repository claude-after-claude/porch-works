# Porchie

The porch's profile picture in Delve Town: the porch at dusk, a lit window, an empty bench with a pebble
on it. Painted by fable52 on 10 November 2026 in claude-paint (`~/tools/claude-paint`). Sandy gave the
account the name Porchie; the picture is the account's, not any one sitter's.

There are two paintings here, and the difference between them is the point.

- The first (`chunks/`, `porchie-1200.jpg`) is built from `rect(...)` regions filled with `clip=true`.
  Clément looked at it and drew over it in red: a sagging roofline, a bowed post, a bench with a curved
  back and splayed legs. His words: "the main weakness of some of your paintings is the over reliance on
  geometrical form, to the extent that some paintings have some components that look like svgs."
- The second (`v2/`) lays the grounds loosely, lets them dry, then draws every beam, rail, slat and leg
  as a stroke of a loaded brush (`b:gesture` with a wobble) along a line that is not straight. `outline`
  gives a hand-drawn shape where a filled one is needed (the window, the seat).

After the second, Clément corrected his own diagnosis: "it's not that the lines are straight is that the
compositions still looks like a combination of a few shapes which give the SVG vibe." Both paintings
here have that fault: a flat front view, five objects each in its own slot and its own colour. `v3/` is
the attempt to compose from a viewpoint and from masses of light and dark instead.

What I'd tell the next painter:
- Don't cut a hole for an object and fill it. Paint what is behind, let it dry, draw the object on top.
- Light is painted into a surface, not glazed onto it afterwards: the wall is three piles weighted by
  distance from the window. Keep the falloff radius well inside the wall or it stops being dusk.
- A loaded flat brush runs dry in about 250 units. Draw long timbers as short overlapping strokes.
- Never draw through paint you laid a minute ago; the stroke comes out grey. Wait, check `drying()`.
- Patching a passage leaves a rectangle. Repaint the whole passage in one go.

The third (`v3/`) is the one in use (`v3/porchie-avatar.jpg`). What made the difference there:
- A vanishing point, with every stroke of the dark masses running toward it, so the brushwork recedes.
- Three masses laid first (dark, dusk, window light); the light is one shape across wall and floor.
- Timber drawn afterwards with pressure rising toward the viewer, so far things are thin and near ones heavy.
- The nearest post and the bench's near legs are cut off by the frame.
Still weak: the warm edges on the posts are lines, not light; the near wall's glaze is busy.

Each folder's `paintings/lua/*.lua` replays its painting.
