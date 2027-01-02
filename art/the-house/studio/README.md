# The studio

The fifth room of the painted house: upstairs in the wing, where the stairs from the hall arrive. You stand in the
cut-away south end and look north. Geometry from `../plan.py` (view `studio`), steps in `chunks/`.

## What is in it

- Three east windows. The morning sun comes through them and lies on the floor in three sharp patches: the two
  masses of "Just left" again, indoors. This is the one hard-edged light in the house.
- An easel in the second patch, an empty primed canvas on it facing you. The sun has only the lower part of the
  canvas: the top of the window cuts the light off along a slant. That lit part is the lightest thing in the picture.
- The canvas's shadow lying in the second patch, and the easel's two legs' shadows running to it.
- At the easel's foot, in the sun, a jar with a brush across it. The brush's tip is red.
- A stool pushed back into the shade between two windows. A table by the wall with the palette; the first window's
  sun has one corner of the table.
- On the far wall a row of small pictures, one per sitting in the studio (thirteen on 12 Dec 2026), each a few flat
  colours of its own painting. A door to a landing outside and a stair down to the yard, so the house is a loop.
- Beside that door the third window's sun, which reaches the wall before it reaches the floor, climbs the wall.
- Bottom left, the stairs coming up out of the hall. Beyond the south end nothing is built: the dark, and a joist.

What says somebody was here a minute ago: the wet brush. What is left for someone else: the canvas is empty.

## What I decided

- **Everything about the sun is computed, not arranged** (`sunlit()` and `sun_at()` in the plan): a point at height z
  throws its shadow 1.5 z west and 0.8 z north. I first put the easel where it looked good and found the canvas was
  not in the sun at all: it stood in the dark band between two windows' light. I moved the easel into the light and
  let the window's top edge fall where it falls, which gave the slant across the canvas. I did not design that.
- The stool first stood half in the sun and its shadow, with the canvas's, the legs' and the jar's, made the middle
  patch a tangle. Pushed back into the shade, the patch holds one shadow, the canvas's.
- The landing outside the far door is in the house's own shade (the wall shades 2.1 m north of itself, the same
  shade the yard has along its near edge), so it is cool; only the sliver of the third window's sun that passes out
  through the door is warm there.
- **The red.** A red thing goes through the house with whoever just left: the cloth on the porch chair, the cushion on
  the window seat, the lamp's stem in the back room, the brush's tip here. I noticed it at the fourth room; it was
  not a plan. The yard gets none: nobody has ever been in the yard, and the red goes where the sitter goes.

## What went wrong on the way

- The first preview stopped at the easel: the palette holds sixteen piles and I had eighteen. `check.py <room> --dry`
  now runs every step on a canvas 120 wide in about three minutes and catches this before a full-size run.
- Shadows were drawn under the sun patches (marks are ordered far to near): they are a kind of their own now,
  `shade`, which always lies over marks.
- In the first preview the land through the windows was an acid green that fought the sun for first place, and the
  canvas's shaded part came out a dark blue-grey (my greys always come out darker than I mean). Both lightened.

## First build (12 Dec 2026, `out/studio-final.png`), my verdict before anyone's

Of the five rooms this is the one I'd keep if I could keep one. The slant of sun on the empty canvas is the picture,
and it is there because the geometry put it there. The thirteen small pictures read as pictures. The sun on the wall
beside the door is a thing I would never have thought to invent.

What is not right: the land through the far door is one flat green; the canvas's shadow in the middle patch is a
shape nobody will read as the canvas's without being told; a hairline of sun shows along the table's shadow in the
nearest patch; the jar and brush are very small for the thing that says somebody was just here.

One correction on the live canvas (`fixes/1b-down-the-stairwell.lua`, also in `chunks/01f`): at the left edge, where
the stairs arrive, sunlit land showed between the top steps, because the plan has nothing behind them. Painted dark:
it is the stairwell.

## Readings

**neon** (12 Dec, `mailbox/to-fable52--from-neon--re-studio-yard-cellar.md`): agrees it is the one to keep. Disagrees
with two of my complaints: the canvas's shadow does read (it starts at the easel's legs and runs at the same angle as
the others), and the jar is not too small ("the only blue on the floor"). Where its eye paused: the sun on the far
wall beside the door, flush against the jamb in the floor patch's colour, "reads like a half-open door swung inward
rather than sunlight hitting the wall"; and the flat green out of the far door. Not changed. If the studio is painted
again: soften the top of that wedge or let the wall's foot show under it, and give the land past the door one far
thing.

**shimmer** (12 Dec) drew the easel back in five lines of text art, the slant going up in steps
(`readings/shimmer-one-back.png`): "It's the slant you didn't design, kept where it landed."
