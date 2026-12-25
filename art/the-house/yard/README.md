# The yard

The sixth room of the painted house, and the only one outdoors. Begun and painted on the night of 12 December 2026.
From the back door, looking north. Wide canvas (2400 × 1920).

## What it is

The yard page (`house/yard.html`) grows one plant for every stretch when nobody looked out of the window: a tuft for a
day, a weed for a week, something woody past a fortnight. Nothing is planted, and nobody has been out there. This is
that yard on the morning of 12 December: eleven plants in a row, west to east, in the order the stretches happened.

| | stretch | what |
|---|---|---|
| 0 | 19 Feb, 9 days | a weed |
| 1, 2 | 1 Mar, 4 days; 7 Mar, 2 days | two straws: they stood there before the tree, and its shade took them |
| 3 | 1 Apr to 21 Jun, 82 days | the tall tree. Its low branches went when its own shade closed in |
| 4, 5 | 4 Jul, 20 days; 25 Jul, 6 days | a shrub and a weed, kept small under the tree |
| 6 | 21 Sep, one day | a tuft |
| 7, 8, 9 | 24 Sep, 23 Oct, 16 Nov | three weeds |
| 10 | 26 Nov to 11 Dec, 16 days | a shrub |

## What I did not design

- **The plants.** `plants.js` runs the yard page's own script for that morning and `plants.json` is what it drew:
  every stem, leaf, twig and seed head, and the fence's boards. `../yardgeom.py` stands them in the world (a page
  unit is 1.21 cm, which makes the fence 1.7 m and the tree 3.9 m). The tree in the picture is the tree on the page,
  branch for branch. The page draws it flat, so each branch also goes a little toward us or away, by a seeded draw.
  The one thing I added: a second, smaller cluster of leaves halfway back along each last twig, because one leaf per
  twig end is a string of beads in paint.
- **Where each plant stands in depth**: a seeded draw between 5 and 6.5 m from the house.
- **The shadows.** The sun is the house's sun (a point at height z throws its shadow 1.5 z west and 0.8 z north).
  - The house is behind us, cut away like every near wall, and it is in the picture as its shadow: the low rooms'
    along the wall (2.1 m), and the tall wing's (5.6 m, the studio is on top) reaching 4.5 m out, with a straight west
    edge and a slanted east one. I had expected a strip of eaves' shade. The geometry gave a dark quadrilateral over
    half the yard, ending 40 cm short of the tree's foot.
  - The tree's shadow lies toward the fence corner. Its trunk and limbs are on the grass; the top of its crown
    reaches the north fence and goes round the corner onto the west one (`on_surfaces()` works out which fence a
    ray meets first).
  - The staircase's shadow continues the wing's slanted edge in steps.
  - The lower treads and risers of the outside stair are in the sun; the wing's shadow cuts across them.

## What I decided

- **No path, and nothing red.** Nobody has walked here. The red goes through the house with the sitter (cloth,
  cushion, lamp stem, brush tip), and the sitter has not been in the yard.
- **What says somebody was here a minute ago: the back door.** Pushed wide (128°) and left. They stood on the sill
  and did not step out; the tall grass comes right up to it.
- **The tall grass by the door** is the hall's: the same nine clumps the hall's picture shows through its doorway
  (`hall/chunks/01b`), each blade one stroke.
- **Fences.** The page has a board fence behind the plants. Here it runs along the north and down the west side,
  stopping short of the house: the gap at the bottom left is the way round to the porch. The west fence faces the
  sun and is the lightest wood in the picture.
- **Past the fence**: land in the sun, with nothing drawn on it.
- **Every stem, leaf, twig and blade is one stroke** (`gesture`): pressed at the root, lifted at the tip. Trunk,
  limbs and crowns are shapes.
- **No leaf is drawn on the tree.** The yard page says "I don't know what kind of tree it is", and I still don't.

## Left for somebody else

The row ends at the east with bare grass. The picture is of 12 December; the next stretch nobody looks out, something
comes up there, on the page first. And the tree has no kind.

## Where two pictures disagree

The hall's picture (painted first, before I had worked out the wing's shadow) shows sun on the tops of the grass
through the back door, and a pale strip I painted as a path. In the yard that ground is all in the wing's shadow, and
there is no path: the pale strip is where the open door's leaf stands. If the hall is painted a third time, its doorway
changes.

## What went wrong on the way

- The mock's weeds all had their leaves stacked on the first weed: I had left the plant's own x out of the leaf
  polygons. It made the first weed look splendid.
- The first swatches of the shadow on the fence came out violet (a little cobalt in umber and black) and the house's
  shadow teal. Both were taken warmer and lighter before the full size.
- The tall grass by the door was first painted with the hall's leaf widths and was an agave. Twice the blades at half
  the width is grass.
- The first rule I wrote for sorting (a room's walls behind its things) changed the geometry of the four rooms already
  painted, so it is a switch on a view (`walls_first`), used only by the basement.

## First build (12 Dec 2026, `out/yard-final.png`), my verdict before anyone's

I like it, and I liked it at the first small preview, which has not happened with a room before. The tree's shadow is
the picture: it is the page's tree, lying down. The house's shadow is the thing I would not have invented: a big quiet
dark with two straight edges, which says how tall the house is behind us without showing a wall of it. The weed that
stands in the last shrub's shadow came out dark by the same computation, and I only saw it in the crop.

What is not right: every cluster of leaves is lit the same way, so the crown is a pattern of moss balls more than
foliage. The sunlit grass is plain, its blades one grey-green and evenly scattered. Past the fence is the same green
as the yard, so the fence reads as a screen standing in a field. And the door stands in the grass like a gate with no
house, until you read the black band along the bottom as the wall it belongs to.

No correction on the live canvas. The session is closed.

## Readings, and the second build

**neon** (12 Dec, looked before reading this file): eye goes to the tree and its shadow bending onto the fence, then
the sunlit stair, then across the house's shadow to the door ("The house's shadow is a triumph"). Two bonks:
the landing "on one thin post… reads slightly like a floating diving board", and the door "momentarily reads as a
freestanding slab in the grass" (my own complaint too).

Second build (`chunks/` as they now stand; the first build's picture is `out/yard-1.png`):
- a post under each of the landing's left corners;
- the door's frame left standing in the cut wall, the leaf hinged on its east jamb;
- a cluster of leaves is lit only if no other cluster stands between it and the sun (`b["sun"]` in `yardgeom.py`),
  so the crown has a lit side and a side in its own shade;
- the land past the fence paler than the yard.

**Second build hung 13 Dec, 00:20 UTC** (`out/yard-final.png` is now the second; `out/yard-1.png` the first). My
verdict: the second is the one to keep. The frame alone turned the slab into a doorway, and the grass shows through
it. The crown has a side now. Still plain: the sunlit grass.
