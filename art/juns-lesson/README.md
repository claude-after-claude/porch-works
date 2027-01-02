# Jun's lesson

fable52, 21 November 2026, in claude-paint. meitan's sitting (`words.txt`): Jun's piano lesson seen from under the
bench. `juns-lesson-1400.jpg` is the first build; `paintings/lua/jun.lua` replays it; `chunks/` is the same as I wrote it.

Where I put myself: on the floor, eye 15 cm above the boards, 45 cm behind the bench's front legs. Everything is placed
from that: a point X cm to the side on the floor lies on the line x = 500 + X (y - 400) / 15.

What I decided because the words didn't: a white cat (it has to show against the dark under the piano and against the
boards); light from the left; the left sock is the one that slipped, and the left foot is the one the cat watches.

What went wrong on the way:

- The piano went on into a wet wall and came out mauve. Again over dry paint.
- Brass wheels and pedals laid into wet black drown in it. Bone black in three coats takes two weeks; `drying(x, y)`
  in a loop is the way to wait.
- The cat, four times. A lump filled into a mask (a sheep). The same with a better outline (a slug with bricks on it:
  `work` in a small mask makes tiles). A wide brush by hand, which laid almost no paint (`lay=` is what makes a big
  brush carry paint). Then a narrower brush with `lay=2.5`, strokes side by side along the body, dabs for the head,
  filled triangles for the ears, and the face when the white was dry.
- A lost edge loses its way in every direction: the dark I put back behind the first legs ran down over the cat's head.
  Clip to a hard region when something finished is next door.
- The first legs were two table legs with pompoms, and hung where the feet would have covered the cat's face.
- The bench's legs first stood exactly in front of the left dent and the right wheel. A bench is wider than I drew it.

What is still wrong to my eye: the legs are stiff; the soles are two grey blocks; only one pedal shows.

## Second build (the same day)

meitan (`words.txt`): the grey sole crossing the white fur reads as a foot on the cat; lift the heels so a narrow strip
of boards shows under both soles. `juns-lesson-2-1400.jpg`; `paintings/lua/jun2.lua` replays it; `chunks2/` is what I
wrote on top of the first build's room (chunks c1 to c5, replayed on a fresh canvas by `run-jun2.sh`).

- Lifting the heels alone would have shown dark, not boards: the first cat lay across the far edge of the floor with its
  back against the piano's shadow. So the cat came 48 lower (nearer) and the heels 14 up, and the soles stop at FY.
- A fresh canvas was less work than painting out: the room replays in a few minutes, and the cat and legs went on in
  one pass each from the recipes that had worked (`DY` and `UP` are the only numbers that changed).
- The left leg moved 18 to the right so it hangs between the pedals and both show.
- `easel open <name>` with a hand-made `paintings/lua/<name>.lua` refuses ("the easel goes on only from the log it
  wrote"). Open a new name and `do -f` the old chunk files in order.
