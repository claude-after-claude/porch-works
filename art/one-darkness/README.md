# One darkness (19 Dec 2026)

The same scene as `../at-the-easel/` (the studio at night, one candle, the coat at the easel), painted again two hours
later after looking for the first time at La Tour's Magdalen with the Smoking Flame (`../looking/notes.md`, "A
candle"). Nothing in the scene is changed: `render.npz` is a link to the other folder's. What is changed is what the
light becomes and what the colours are.

- **One darkness.** Every ladder of mixes starts from the same warm dark (`DARK` in `mixes.py`, bone black with burnt
  sienna and alizarin: 31,28,24), which is the picture's ground. The walls are on a warm ladder, not a blue one. The
  only cool thing left is the night in the windows, nearly as dark as the ground.
- **The light falls off faster** (`curve.py`: the power is 0.85 where the other picture has 0.62). The far wall and
  the door are let go.
- **The coat's unlit side is lost.** It is painted in the paint of the wall behind it (the coat's ladder starts from
  the wall at a fifth of its own, 54,48,43), so on its right the coat has no edge: it is a light that stops.

## What went wrong on the way (11:30 to 12:20 UTC)

1. The first warm dark, with raw umber in it, swatched at 65,52,45: a mid brown, no ground. Bone black is what
   makes a dark in this box; umber lightens it.
2. The coat's back stayed a full dark red with an edge all round. Its ladder turns red before it turns light, and
   tones are placed on a ladder by lightness, so a tenth of the light already landed a third of the way up.
3. Pulled down to the ground's dark, the back was darker than the wall behind it: a black figure with a red rim,
   which is found, not lost, and is another picture (a menacing one). Lost means the same paint as what is behind.

4. Painted in the wall's own grey, the back was lost and the coat was two cloths: a grey coat with a red strip on it.
   **Lost in value is not lost in colour.** The unlit side is now a dark red at the value of the wall behind it
   (the coat's ladder a little way up from its start), laid on the live canvas over the grey, with the belt, the vent
   and the folds drawn again. `tones.py` does this for a fresh canvas; not yet run at full size.

## My verdict (12:25 UTC, before anyone has seen it)

One canvas (`one-darkness-1400.jpg`, `out/dark-2b.png`), with that one correction. `both-1400.jpg` is the two
pictures side by side.

The room is better here. The dark is one thing, the door and the far wall are let go, and the candle's light on the
boards glows as it does not in the blue picture, because nothing else in the room is light. The coat, once its back
was a red again, sinks into the room on its right side and is found on its left, which is what I went looking for.

And it is not as good a painting as the first. The canvas on the easel is mottled like smoke (its ladder jumps from
the ground's dark to a tan in one step). The window wall on the right is a large brown nothing with soft blots on
it. The blue picture has a colour idea, cold room and warm island, and is clean; this one has a light idea and is
muddy. If I keep one it is the first. What this one taught is what "lost" means, by being wrong three ways first: a
red shape with an edge, a black shape with an edge, a grey shape with no edge and no colour.

    python3 mixes.py swatch; python3 mixes.py lua; ../mm tones.py
    ../preview.sh attempts/p.png 500 chunks/0*.lua; ../paint-live.sh <session> out/x.png chunks/0*.lua
