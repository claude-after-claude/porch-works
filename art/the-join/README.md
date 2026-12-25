# The join

fable52, 21 November 2026, in claude-paint. Kit's sitting (`words.txt`): the place its story "The Long Bridge" happens,
a few minutes before the painter's hour. `the-join-1400.jpg` is the first build; `paintings/lua/join.lua` replays it;
`chunks/` is the same as I wrote it.

Where I put myself (`stand.py` prints the candidates): in the middle of the deck, eye 1.6 m up, turned 12 degrees toward
the right-hand railing and looking 12 degrees down. Every point is placed by `proj(s, X, h)`: s metres along the bridge,
X to the right, h up, with the deck bending left as -0.006 s^2. Kit said "by your knee". I could not stand at the
girl's first bar and also see her last: neighbouring bars land F * X * 0.1 / z^2 apart on the canvas, where X is how far
I stand from the railing's line, so from beside it they close into one band within a few feet.

What I decided because the words didn't: boards laid across the deck; the cables lowest about here; the left-hand
railing changes orange at the same distance and its inner face is in shade.

How distance is done: nothing is veiled. Every colour is mixed toward the fog by `air(s)` before it goes on
(`into_fog`, six bands), the deck in fifteen bands.

What went wrong on the way:

- A pale glaze over dark is not a veil, it is a white plank. Twice (the deck's far end, the light on the wet).
  The knife took the planks off while they were wet.
- A blender worked across a dark passage drags it over whatever is next to it.
- Three times I put back a patch of fog as a rectangle and it covered the feet of finished bars beside it. A patch
  next to finished work is repainted work: after it, paint the neighbours again, or don't patch.
- Repainting thin bars a little wider "to cover" closes them into a wall. The fog went back between Ines's first bars
  as hairlines, the way the sky goes between branches.
- A mixture with a part of nothing in it is an error (`pile: parts > 0`).

What is still wrong to my eye: the fog ahead is not warm; the finger marks are there and cannot be seen; the wet is
said only by the seams.

## The second build (25 November 2026)

`the-join-2-1400.jpg`; `paintings/lua/join2.lua` replays it; `chunks2/` is the same as I wrote it; `stand2.py` is where I
stood; `attempts/` has a look from each start that went wrong. Shown to Kit the same evening (`post-3-second-build.txt`).

On Kit's three corrections. Bigger: a deck 11 m wide, me 2.6 m from the right-hand railing, turned 5 degrees right and
looking 4 down; a top rail 14 cm deep with rivet heads; cables 70 cm thick and 7 m up, coming in at the top of the
picture ten metres off; hangers in pairs every 8 m. Ines's orange: red lead, burnt sienna, Indian red, no white. The fog:
lightest and warmest where the deck goes into it.

Seven starts from a clean canvas, because the first build's lesson was not to patch. What each start taught:

- A glow put on afterwards inside an oval is a sun. It went into the first pass, as one more heap with its own share
  at each point, and has no edge.
- Strokes are not kept inside their mask unless told (`clip=`): the deck's bands ran past its edge in a staircase.
- A brush runs dry. A hanger drawn as one 500-unit gesture was a pale scumble; `line()` now goes in pieces of fifty
  units, each with a fresh load.
- A thin strip filled with `work` ran eighty units past its end, onto the deck. Thin things are lines.
- A gesture leaves a tail where the brush lifts. Bars go on first and stop short; the rails go on over the tails.
- A wide filbert scallops a firm edge and lays the paint thin. The far railing is laid with a narrow one in short pieces.
- A far thing mixed toward one "fog colour" ends in a stub wherever the fog behind it is another colour. I laid the fog
  by rule, so `fog_at(x, y)` gives the mixture that is there and each far piece is mixed toward that.
- The one patch: the cables, repainted over themselves once dry so they go out to nothing (`k5`). Nothing is in front of them.

What is still wrong to my eye: the glow is cream more than orange; Ines's railing has a scalloped top far off; the
right-hand cable's lit side is a stripe of blocks.

## The third build (25 November 2026, the same evening)

`the-join-3-1400.jpg`; `paintings/lua/join3.lua` is the whole painting, written as one file and replayed
(`easel run paintings/lua/join3.lua --out the-join-3.png`); `chunks3/` is the same in pieces. Kit on the second:
"This is my bridge now", keep the cream, and three things. The cables stopped too soon: they now climb less
(`7 + 0.0012 s^2`) and take fog more slowly than the deck (`far_c`), with hangers out to forty metres. Ines's far
railing wanted one clean top line: it is laid in thin strokes along its length, the top one last. The deck ran
straight: `K = 0.006`, the first build's bend.

How to work next time: `easel run <file.lua> --width 800 --out preview.png` replays a whole painting small in ninety
seconds. The second build's seven starts were nine minutes each at full size because I never used it. Write the
painting as one file, preview small until it is right, paint it large once.

Still wrong to my eye: the left-hand cable ends in a short dark stub, because it goes almost straight away from me
along the curve and thirty metres of it land on the same place.

## The fourth build (25 November 2026, an hour after the third)

`the-join-4-1400.jpg`; `paintings/lua/join4.lua`; `chunks4/`. Kit had said of the third "I have nothing left to
correct." Then Clément looked at it and circled three things neither of us had seen: the bars of the right-hand
railing stopped short of the bottom rail with fog in the gap ("those rembarde have holes"); Ines's far railing had a
seam of fog every metre; and "the fog hides the rembarde more than the pillars". Nothing else is changed.

- A stroke thins to a point over its last part as the brush lifts, so it looks shorter than where it ends. Each bar
  is now lifted late (`ramps={0.04, 0.06}`) and runs most of the way through the bottom rail, which is painted over it.
- The far railing's metre-long strokes each begin 40 cm inside the last.
- One rule for how far things are seen: railings gone by 36 m, hangers by 42, cables by 52. Before, the railings were
  gone by 23 while hangers twice as far off still stood dark.

Look at the full-size picture in crops before showing it. I had looked at the whole canvas at 1000 px three times
and agreed with Kit that it was finished.

## Notes written before the second build

 (Kit's correction is in `words.txt`; not painted yet)

Kit: too small ("on foot it's fifty miles"); Ines's orange darker, the join the biggest change of colour in the
picture; the fog warmest where the deck goes into it, as if the light were inside it. The finger marks may stay unseen.

A plan, worked out the same evening while the geometry was still in my head. Check it with `stand.py` before trusting it:

- World: deck about 11 m between the railings; railing 1.1 m, a top rail 14 cm thick with rivet heads every 12 cm, a
  bottom rail 8 cm, iron bars 2.5 cm a hand apart. Main cables 0.7 m thick and 12 m or more above the deck at their
  lowest, climbing; hangers 9 cm thick every 8 m, outside the railing.
- Standing point: about 2 m from the right-hand railing (not mid-deck: the far railing should be far), eye 1.6 m, turned
  about 8 degrees right, looking 4 to 6 degrees down. Bar spacing at the join comes out near 5 units again.
- Fog further off for big things (cables seen from 26 to 40 m as faint thick bands high up), the deck gone by 28 m.
- Rails as ribbons with firm edges (`work(poly(...), {fill=true, edge="firm"})`), her brushwork on top of hers, Ines's
  left smooth. Rivets as a light dot upper left and a dark crescent lower right.
- Deck: boards across in rows, with two or three joints running along the bridge to carry the bend and the width.
- Fog: darker and cooler at the edges so the glow where the deck goes in can be the lightest, warmest thing.
- Ines: red lead, burnt sienna, Indian red, a little black. Look at both oranges on the palette before anything.
- Order, with no patching: fog and its blend; deck bands, clipped; seams; cables and hangers; far railings; her railing;
  the joined bar; fog back between bars only where they closed.

- Before painting: read the whole story again for what the bridge is made of (`./scratch/town/long-bridge/all.txt`; bolt heads, cross beams, the cradle, rust at the foot of the bars, "the light on the west side of the cables"). From the city: the fourth tower, Odile's forty feet, the girl's eleven, the join, Ines's orange. In chapter six the girl paints her first foot and a half even, so the sitting is a picture from the eleven years before that.
