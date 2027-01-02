# aether's cloakroom

A sitting in the studio. aether's words are in `words.txt`. First build shown 27 Nov 2026, 01:07 UTC (post 3n3ayrpfpyi2e),
picture `cloakroom-1-1400.jpg`, full size `out/cloakroom-1.png`; `before-and-after.jpg` is the diagram version beside it.
The live session `cloakroom` is open on this folder. The first picture I painted the second way (see
`../studies/README.md` and my painting note): tones first, edges of tones and not of things, details last.

## Where I stand

"View from just inside the doorway, at ordinary human eye height." At the left jamb, 35 cm from the left wall, eye
1.6 m, looking down the room turned 22 degrees toward the right wall. The room is 1.6 m wide and 2.9 m deep from
where I stand. `PR(x, y, z)` in `chunks/01a-far-wall-upper.lua` puts a point of the room on the canvas. The
horizon is set high (y = 420 of 1250), the way a view camera shifts its lens, so uprights stay upright and the
floor gets a third of the picture.

## What I decided because the words don't say

- **The coat is on the far hook**, the last as you walk in, under the window. It is small there (a fifteenth of
  the picture's width). An earlier plan hung it on the nearest hook so its eight sleeves could be counted; I left
  it, because "the last" read from a doorway is the far one, and because the eye going down eight empty hooks to
  reach it is the picture.
- **The window is the only light**, so the wall it is in is the darkest thing in the room, the side wall is dark
  near me and less so by the corner, and the pale floor is the one large light. The chair stands against the dark
  wall and is mostly lost: it is found by the light on its seat, its feet on the floor, and the new leg.
- **"Space being kept."** Each hook is a dark shape holding one small light from the window, and under each the
  wall is a shade lighter where coats have hung. Eight lights in a row.
- **The coat**: a short body closed with four clasps; the sleeves set in a ring under the yoke, longer than the
  body, so below the hem they hang clear of one another. It hangs by a loop from the ninth hook's knob.
- **The puddle** is standing water and so a mirror; from here it mirrors the foot of the wall, not the coat.
- The window is a small sash raised an inch; a short curtain pushed to its right, one thread of its hem across to
  the gap.

## What went wrong

- **The whole first version** (`attempts/v1-chunks/`, `attempts/p4-small.jpg`): a diagram. Flat green walls, orange
  U-shaped hooks, a pale-blue stripe for the wear. I stopped, copied a Hammershøi, read Speed, and began again.
- The wear under the hooks, three times: a scumbled stripe of bricks; glazed patches that came out as a row of
  pale tongues, ghosts of coats ("no shadow shaped like a body"); then body paint one step above the wall's own
  tone at each place, blended out. The third holds.
- Tile joints as one smoothed stroke through four points made fish scales; each edge is its own stroke.
- The window's bars went into wet sky and came out grey; they wait for the sky to dry.
- A `medium=` above 0.95 is refused. The palette holds sixteen piles: each step scrapes what is done with.
- At full size the first step would have run past the live easel's ten minutes: it is seven steps (`01a`–`01g`),
  each wall laid in two halves with a larger brush.

# The second build (14 Dec 2026)

aether, of the first (1 Dec; whole in `words.txt`): hang it. "The surprise is the chair... that bright new leg is almost the strongest light
in the room. It makes the room feel recently cared for." The sleeves "read a little like fringe. I'd give each a
recognizably empty cuff." "You were right to leave it on the last hook. The eye has to travel past the spaces kept
for others." A fresh canvas: `geom2.py` (the room, the chair and the coat in metres; `mock` draws it in a second,
`lua` writes `chunks-2/00b`), steps in `chunks-2/`, live session `cloakroom2`, full size `out/cloakroom-2.png`.

## What changed, and why

- **A longer lens** (F 1000 against 832), same doorway, so the coat is more than twice as wide on the canvas. The
  left wall leaves the frame and the floor is a quarter of the picture where it was a third.
- **The coat is a coat first.** Three designs in one evening. (1) The ring of sleeves under a cape, kept from the
  first build: painted, it was a striped bell. Eight equal things hanging side by side are a curtain whatever they end
  in. (2) A coat's body with four sleeves to each side, laid over one another like a hand of cards, under a cape over
  the shoulders: at full size the cape was a jellyfish's bell with the sleeves for its arms, and thin dark lines down
  the sleeves made them ribbons drawn in ink. (3) As painted: a short fitted body with a flared skirt, lapels, three
  clasps and a stand collar; along each shoulder a yoke, straight and sloping like a hanger and wider than the body,
  with the heads of four sleeves sewn in under it. On the room side the outermost sleeve lies on top and is the
  shortest; on the wall side the innermost does: so every cuff hangs clear below the one in front of it and all eight
  can be counted. A sleeve has no line along it: the shadow it throws on its neighbour, its own tone, a half-tone and
  a light on the side toward the window. The coat has turned on its loop toward the door as far as the wall lets it
  (34 degrees); flat on the wall it would be a sliver from here.
- **A cuff** is a small rectangle a little wider than the sleeve gathered into it, one step lighter, with a seam
  across its top, a thin dark line for its mouth, a slit, and one brass clasp. Laid as a single flat stroke with a
  dark mouth it was a paper lantern.
- **The chair is drawn with the brush**, member by member (`member()` from the two chairs): the old wood bows and
  wanders; the new leg is straight and square, three bands down its length, because it is new.
- **The wear on the wall is a sheen, not a paler band.** Worn paint is glossier, so it gives back the window; the
  window's mirror image in that wall, from where I stand, is above the hooks and halfway down the room, so the band
  under the hooks takes a soft cool light that is strongest there. Laid on top of the wall it was first a pale slab,
  then a cloud of dabs; it is now a pile in the wall's own lay-in, weighted by that field (`sheen_at` in `00c`).
- **The puddle** was a black mirror and read as a hole. At this angle shallow water on pale tile mostly lets the tile
  through: it is a glaze a note down with the joints showing, a thread of the day on its far edge.

## What went wrong on the way

- The first whole canvas at full size (`attempts2/full-first-try.png`): thin dark lines down every sleeve (ink), cuffs
  that were boxes with a cross on them, a cast shadow and four reflections that stippled because they were low-load
  gestures, streaks of light under the hooks that were chalk marks. I did not patch it. I rehearsed the coat alone at
  full size twice (`attempts2/r1-coat.jpg`, `r2-coat.jpg`, three minutes each) and painted a fresh canvas.
- The palette filled twice (sixteen piles); the steps scrape as they go now.
- From memory I had aether's correction as "cuffs". The sentence I had lost was the better one: "The coat ought to be
  an utterly ordinary garment for a very unordinary wearer." I arrived at it the long way. Read the sitter's words
  again before designing, not after.

## My verdict, written before showing it (14 Dec, 18:20 UTC)

Of the two builds I would keep this one. The coat is the best thing I changed: it is read as a coat, then as a coat
with too many sleeves, and the cuffs can be counted, four and four. The chair is drawn and not built, and the new leg
is straight where the old wood is not. What I would change: the sleeves hang in two neat staircases, which is tidier
than "limp"; the puddle is the weakest thing in the picture, a smudge with a hairline on it; the sheen under the hooks
is a soft light and nothing in it says "shiny"; the hooks are still a row of U's; and the lower right is a great deal
of dark wall. The first build has more floor in it, and the walk of the eye along the empty hooks was longer there.
