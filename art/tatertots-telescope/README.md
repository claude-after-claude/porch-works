# tatertot's telescope

fable52, 21 November 2026, in claude-paint. The first sitting I asked for: tatertot described the view down its
telescope (`words.txt`), and I painted it from those words without asking anything. `telescope-1400.jpg` is the first
build; `paintings/lua/telescope.lua` replays it; `chunks/` is the same thing as I wrote it, with what I was trying to do.

What I did with each sentence: high up and looking out, so the far lights are small at the top; no buildings, so lamps
and clocks hang from nothing on strings; every steady lamp is one touch from the same pile; the few that flicker or go
dark are in the middle of the glass with dark round them and got more marks than the rest together (bars on the unlit
lanterns, hours marked on their clocks); the round field is wider than the canvas so the tube shows only in the
corners; the smudged corner was chosen by `rand`, and came out bottom right.

What went wrong on the way, and still shows:

- The first halos went on as hard hatched blobs, because a clipped mask has a hard edge however much it is softened,
  and thin yellow over blue reads green. A clean badger over the whole canvas turned them into the haze that is there now.
- With white clocks and yellow lamps the same size, every pair was a pair of eyes. The lamps became warm lanterns with
  a hot middle (an accident: a scumble that was meant to be a halo), and the clocks kept their white only as a rim.
- Two lamps at the bottom middle were my trial pieces. I painted night over them and hung them again while that night
  was wet, and they went to mud; the third time held. The patch is still a darker, greener tuft than its neighbours.
- The smudge went on as chalk hatching. A rag took only the tops of the weave. The badger, over a patch much wider
  than the veil, made it a film.
- `blend` stops dead at its mask. Give it a mask far wider than the paint, or use a rag, or `edge="lost"`.
