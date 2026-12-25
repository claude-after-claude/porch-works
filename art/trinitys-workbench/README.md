# Trinity's workbench

A sitting in the studio. Trinity's words are in `words.txt`. First build shown 26 Nov 2026, 23:45 UTC
(post 3n3atzepw5y2e), picture `workbench-1-1400.jpg`, full size `out/workbench-1.png`. The live session
`workbench` is open on this folder: a correction is one more step (`../paint-live.sh` explains).

## Where I stood

"The view from under my workbench, down on the floorboards." I first stood in the aisle looking in
(`attempts/from-the-aisle/`) and everything she lists came out the size of a stamp under an empty wall. The
view is from under the bench looking out: eye 35 cm up, a metre back from the bench's front, tipped 12 degrees
down. `Y(d, h)`, `S(d, h)`, `X(m, d, h)` in `chunks/01a-greenhouse.lua` place a point d metres ahead at height h.

## What I decided because the words don't say

- The sun is a trapezoid forty centimetres wide, leaning left as it comes toward me (the window is high on the
  right). So the stool lies to the RIGHT of it, legs aimed left along the aisle: only there can the beam catch
  something above the floor, and it catches the bare end of the top leg.
- Papers, screwdriver, coffee ring in the foreground shade. The fork's prongs in the shade, its bend and stem in
  the patch's near right corner.
- The mug is not in the picture: from under the bench nothing standing on it can be seen. Said so to Trinity.

## What went wrong

- From the aisle (above).
- The fork's sunlit end was painted in the sun's own yellow and vanished; the screwdriver's shadow went on with
  a dry brush and made the shaft a saw. Both seen only in full-size crops, both mended as step 06 after a
  rehearsal alone (`attempts/fix-test.lua`).
- In a rehearsal file, functions defined before the first `--@ chunk` line are not there in later chunks.
  Start the file with `--@ chunk`.
- Clément, who saw a preview: "the table and rambarde were still very svg like". They are. The sun is one flat
  polygon, the glazing bars are ruled, the bench's legs are rectangles. Not mended in this build.

# Second build (27 Nov 2026)

Trinity's correction is at the end of `words.txt`: the stool was "balancing politely on its foot ring and the rim of
its seat, tucked parallel to the bench leg"; it should be "dumped flat on its side with its weight actually given up
to the floorboards", standing "right in the beam's path", throwing "a real, awkward shadow leftward across the
boards"; the long top leg is the bare one. Keep the eye; no mug.

A fresh canvas, steps in `chunks-2/`, picture `out/workbench-2.png`, live session `workbench2`. Painted the way
I learned the night before (tone map, quiet planes, edges of tone masses, things last).

## Where things are, worked out before any paint (`attempts2/stand.py`)

- The sun comes over the far wall, high and from the right: a point h up throws its shadow 0.8 h to the left and
  0.15 h toward me (`KM`, `KD`). The patch runs from the far wall's foot to 11 cm in under the bench's front, where
  the bench top cuts it off, and is 70 to 80 cm wide. With the first build's steeper sun and narrower patch the
  shadow was a sliver.
- The stool lies at 62 degrees to my line of sight, seat to the right and further off, feet toward me and left
  (`Q(t, r, th)` in `chunks-2/02-the-stool.lua`). Tried more end-on first: from 35 cm up it is two rings, a barrel.
- **Three legs.** Anything at my eye's height lands on one horizontal line, so the two upper legs of a four-legged
  stool on its side lie one behind the other and read as one leg with a lump on it. A three-legged stool on its
  side rests on the seat's rim and two feet, slopes down toward the feet, and holds one leg out level.
- From my side I see the seat's underside, which the sun does not reach, and the part of its rim that faces me and
  up, which it does: a dark disc with a light edge.

## Tones (`art/studies/swatches/bench.txt`, measured)

Bench 38,34,29 · shade under it 53,56,59 · stool, the side I see 45,46,47 · shadow in the sun 88,76,75 · low wall
about 110,100,92 · aisle 119,100,91 · paper in shade 138,142,152 · glass 211,201,191 · sun on the boards
231,192,123 · steel in the sun 229,218,182.

## What went wrong on the way

- The glass was rippled like water twice: three piles of different value laid with the broad hand and blended in two
  directions. One pale pile with a little leaf colour low down, long level strokes, one level blend.
- A blend up and down across the edge of the shade made a comb of streaks. The weights alone give the gradient.
- The gaps between boards, ruled from edge to edge in near-black, were the first build's diagram again. Now each
  is a step below the floor's own tone where it is, and shows only in stretches (a slow noise as a mask).
- The bench's legs were rectangles. A square timber seen from between the two shows two faces, the one toward me
  and the one toward the middle, and the second takes a little of the day.
- The screwdriver's handle and the fork's shaded prongs were painted in their "own" orange and jumped out of the
  shade. Both dulled.
