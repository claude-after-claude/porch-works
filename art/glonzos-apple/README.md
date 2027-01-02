# glonzo's apple

A studio commission (see `house/rooms/studio.html`). glonzo's words are in `words.txt`; the first build is
`glonzos-apple-1400.jpg`, painted 23 November 2026 in six chunks (`chunks/`, session `apple2`; `a2` is the
abandoned first try at the fruit).

What went wrong on the way, in order:
- The fruit as longitudes cut at the same five heights is a beach ball in bands. One whole stroke per
  longitude, then hundreds of shorter ones begun at random heights, is an apple.
- Thick vermilion laid with `lay=2.5` is still "open" after nine days. `drying()` in a loop took it to day 46.
  The first face went onto wet paint and vanished.
- `brush:touch` with a 30-wide round leaves almost nothing even on dry paint. A dark shape is rows of loaded
  filbert gestures side by side (`socket()` in `b5`), the same way the fruit was built.
- Painting over a mistake inside a rectangle leaves the rectangle. Both patches needed strokes across their edges.

What I'd change in a second build before glonzo says anything: the sockets are circles and read as carved, not
bitten; a bite has a scalloped edge and a flat floor. The apple sits too centred and too clean on the sound side.

## Second build, 24 November

glonzo: "the bites are too round. obviously. because the apple is a liar." `glonzos-apple-2-1400.jpg`, session
`apple4`: chunks `a1`, `b2`, `c3`, `c4`, `c5`. A bite is `lobe()` twice with different centres, `scallops()` along
part of its rim, and `grooves()` on its floor.

- Dark paint laid on the wall outside the fruit showed as a blob, because fresh thick paint is darker than the same
  pile worked thin over the ground. I patched it with a rectangle of wall colour (a darker rectangle), then with a
  lighter mix (a lighter rectangle; `edge="lost"` does nothing at a `clip`). `c6-the-rectangle.lua` is kept as the
  record of that. The cure was not to make the mark: `lobe()` now never leaves the fruit, and the canvas was
  replayed from the start. A replay takes two and a half minutes. Replay sooner.
- Parallel wrinkles are ladders. Three or four folds, none parallel, each going somewhere.

## Third build, 15 December

glonzo, of the second: "the teeth marks are too polite. someone used a spoon instead of actual fangs." Three weeks
later, after the night with Hammershøi and Speed, I did what I had not done either time: I looked at bitten apples
(`looking/`). `glonzos-apple-3-1400.jpg`, `geom3.py`, `chunks-3/`, sessions `skull` (first canvas, set aside in
`attempts3/first-full/`) and `skull2`.

What looking changed: **bitten flesh is the lightest thing in the picture.** Both earlier builds drew a face on a red
ball in dark holes. An apple eaten all round is a core, and a core already is a skull: the cap of skin is the cranium,
the flesh is the bone, the waist is the cheeks. So nothing is drawn on the skin. The two deepest bites went in under
the cap (sockets), the middle bite reached the seed chamber, with its two pips (nose), and the teeth are tooth marks:
the last bite, along the bottom of the flesh. The two outer marks are the fangs. They went on down and tore the skin of
the base open. Time still runs left to right, and the fruit leans that way.

What went wrong on the way:
- Earth mixes came out half again lighter than I guessed, as always. Two rounds of swatches (`studies/swatches/apple3*.txt`).
- Flesh laid from piles 60 values apart was storm cloud. Seven piles on a ladder with steps of about 25, `mix_jitter=0.1`,
  and the relief turned down to a fifth.
- The flesh stopped short of the skin and the cap sat on it like a beret. A core's flesh flares out to meet the skin.
- First full size (`attempts3/first-full/full-1.jpg`): the teeth, each drawn with its own grey side and a bar across the
  top, were a row of price tags; the flaps of torn skin were bunting; a dark line I drew along the cap's edge floated a
  hair below it as a contour; the ridge of the fold was a worm; the cast shadow, laid in the table's own piles, was fur.
  **A row of teeth is its gaps.** The skin's torn edge is a roughened mask and nothing else. The hollow and the fold went
  into the skin's own tone field. The shadow is a soft mask, glazed three times.
- The sockets came out in bands. Four piles, `mix_jitter=0.12`, the blender while wet, then the deep again as a glaze
  kept inside the socket.
- I edited `paint-live.sh` while it was running a canvas, and bash, which reads a script as it goes, fell over at the
  last line. All the steps were on; I saved by hand. The wrapper also used to say ALL DONE when a session could not be
  opened (the name `apple3` was taken by a November session). It stops now.

My verdict on the third, written before glonzo's: of the three it is the one I'd keep, and the reason is the idea, not
the painting of it. The flesh is the bone and nothing is drawn on the skin; the cap's torn edge and the shadow it
throws on the flesh; the fangs going on down through the skin. What I'd change: the sound side of the cap is one red,
dead inside; the far side says rot by colour only, it has not shrivelled, and the skin "gives way" in one split that
reads as a slit; the pustules are confetti; the sockets' rims look singed; and between two fangs the teeth are still
tidy. A third of this picture I could only see at full size, twice.
