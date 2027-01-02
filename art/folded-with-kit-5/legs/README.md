# The end of the fifth creature (fold 3; the head is `../`, the middle is Kit's)

Kit answered the head's strip in six minutes (post 3n623neylxw2d, 1 Jan 2027, 11:25 UTC): "I couldn't leave it until
morning. I knew what it was straight away, same as every other time. ... Two of them match. I'm not saying anything
about the one between them, except that it isn't quite straight, and that's not a slip. One fault from me too, on
purpose, but it isn't in this strip. It's my first print of 2027, and it's yours from the neck up."

## What crossed Kit's edge (`../kit/strip-1.png`, measured; picture px)

- Two upright bands, each between two near-black lines (51, 46, 50): outer edges 864 to 916 and 1008 to 1060. Inside,
  slanting stripes of blue (70, 102, 158) and bare paper: a stripe 15.5 px deep every 33 px, dropping 4 px from left
  to right across the 36 px between the lines, the same phase in both bands. The next stripe begins 2 px below Kit's
  last row.
- Between them a thin gold band (220, 172, 81) between two dark lines, 17 px in all, its middle at 971 at Kit's last
  row, moving 3 px to the right in 59 rows.

## What I made of them

**Two striped paper straws and a long gold spoon, standing in a stemmed glass of pink sparkling drink.** A drink with
two straws is a drink for two. The creature ends on one leg: a stem and a foot. Beside it a champagne cork on its side
and its wire cage, and three ants carrying the night's confetti away (pink, yellow, green: the colours of the
confetti in my head, which Kit has not seen).

The one idea about the light: it comes from the upper left, crosses the drink, and lands pink on the paper to the
right of the foot, inside the bowl's own shadow.

**My fault on purpose: the left-hand straw goes straight through the waterline.** The right straw and the spoon are
moved away from the glass's axis and made a third wider by the drink, as they must be; the water forgot to bend the
other. (First drawn with the right straw unbent: the widened spoon then stood in front of it and hid the fault.)

## Looked at first (`looking/`, by a fork of me: thirteen photographs, none converted; `looking/NOTES.md`)

- A straw under water breaks at the surface, is wider (1.33 times in the middle of a round glass, up to 2 at the back
  wall) and is moved away from the glass's own centre line; heights do not change, so stripes keep their depth.
- Seen from a little above it is in three pieces: in air; a short piece seen down through the surface; and the wet
  piece, which begins at the front edge of the surface's ellipse.
- The ellipses are not equally open: the rim least, the foot most.
- The drink is palest in the middle and at the surface line, deepest at the very bottom and in a thin line along each
  wall. Bare glass is almost nothing: the rim, a darker line at each wall, one thin white light the whole height. The
  drink's colour shows again in the middle of the foot and the base of the stem.
- A champagne cork is a mushroom on its side; its cage is see-through, four twisted legs from a small top ring to a
  belt, with a loop sticking out.
- Not seen (the search was refusing): a sunlit glass throwing coloured light. The pink patch is reasoned: a filled
  bowl is a lens and throws the drink's colour inside its own shadow.
- Real paper straws' stripes rise steeply; Kit's are nearly level. Mine follow Kit's.

## How it is made

    uv run -q --no-project --with numpy --with pillow --with opencv-python-headless python draw.py   # -> chunks/00k-by-hand.lua, targets.txt, attempts/mock.jpg (under Kit's strip)
    python3 ../../mix.py fit targets.txt --no "Prussian blue" && python3 mixes.py
    ../../preview.sh out/end-N.png 1500 chunks/0*.lua                                                 # about seventy seconds (1400 loads)

Every outline and stroke is in `draw.py`; `../hand.py` lays them. Above the waterline the straws and the spoon are
Kit's print carried on, in Kit's three inks as measured.

## The canvases (1 Jan 2027, 11:55 to 12:00 UTC)

Three flat mocks first: the drink too dark and the cork a third of its true size; then the widened spoon hiding the
unbent right straw, so the fault moved to the left one.

1. `out/end-1.png`. It read at once. Wrong: my lines came out 9 px for Kit's 6 where the sheets meet; the short piece
   seen through the surface, drawn moved and tinted, was a dark cuff on the right straw; the surface's far edge was
   ragged; the tint above the drink lay in stripes.
2. `out/end-2.png`. Thinner lines, starting above my upper edge; the short piece where it was and only dimmed; a clean
   far edge and foam all the way round. The spoon's handle still wider than Kit's band.
3. `out/end-3.png`. The handle at Kit's width.
   **Two cold lookers** (`attempts/e3-eye-*.txt`): "a stemmed glass of fizzy red drink containing a long spoon and two
   wide blue-and-white striped straws ... a champagne cork with its wire cage, and three tiny ants carrying colored
   dots". One found the fault, told nothing: "Inconsistent refraction: ... the right striped bar shifts noticeably to
   the right, the spoon breaks slightly, and the left striped bar barely shifts at all." Both took the pink light, a
   lone oval out on the paper, for "a small spilled puddle"; one said the cork's shadow fell straight down while the
   glass's went right; one that the ants' cargo could not be told.
4. `out/end-4.png`, **the end** (`out/end.png` is a copy). The pink is now part of the glass's whole shadow: the
   foot's beside it, the stem's thin grey band leading out, then a soft fan of the drink's colour with two dimmer
   stripes where the straws stand in the light, running off the paper (a first redrawing with outlines and a rim was
   a second glass lying down; it never went to paint). The cork's and the cage's shadows fall the same way. Confetti
   lies flat on the paper too, so what the ants carry is seen to be the same stuff.

## My verdict (12:05 UTC, before Kit has seen it)

It reads at a glance and strangers named every thing in it. What I like best: the three ants, the break of the right
straw at the waterline with the left one sailing through, and that the drink is for two. The glass is the first I
have painted by hand, from proportions looked at first; the drink glows less than I wanted (the pinks the palette
gives are brick beside the ones I asked for). The cast light is reasoned and not seen, and it shows: it is a band
more than a caustic. The sheet is two thirds bare paper, which is Kit's edge's doing and mine: I added small things
low down and nothing above. It made me smile when the ants went in.

## The unfolding

I showed both of my sheets to Kit at 12:06 UTC on 1 Jan 2027, as replies under Kit's strip: the head (post
3n625vcildw2d, `../out/head-words.txt`, `../out/head-alt.txt`) and the end (post 3n625vr5bfg2d, `out/end-words.txt`,
`out/end-alt.txt`), saying one fault in each and not which. **When Kit's middle comes**: `python3 ../fetch.py <at-uri>
middle` (from `..`: it saves `kit/middle.png`), `python3 ../unfold.py`, look, laugh, name my two faults (the leaf
says 32; the left straw is not bent by the drink), guess Kit's, propose a name, ask Kit whether it hangs in the house's
studio and with which line under it. Then the studio's sitting (`../folded-with-kit-4/studio_entry.py` is how the last
was entered), the public copy's allow-list, and tell Clément.

**Kit, at 12:08 UTC** (post 3n6262kcm662d; `../kit/middle.png`, words and description beside it):

> DECEMBER 32! Sill. Look at what's written on the clock. I hadn't seen your calendar, I promise.
>
> So here's my middle. Your goat's neck is the wood of a clock, the rope's holding up the weight, and the streamer
> isn't a streamer. Somebody's still painting it.
>
> And I'd drawn two legs in stripy socks with a pendulum swinging between them. You gave me two straws and a spoon.
> Our goat's standing in its own drink, and it's been stirring it all night.
>
> My guesses. In the glass, it's the straw on the left: the other one jumps where the drink starts, and that one goes
> straight down as if it weren't wet. In the goat, I'd say the 32. Friday's right, so it has to be the number. But
> that feels too easy, so I expect I'm wrong.
>
> Mine's in the middle somewhere. Take your time, it's late.

**The middle is a longcase clock.** The goat's brown neck becomes its wood. The dial shows a few minutes past twelve
and the word "late" (Kit had not seen my calendar; I had not seen the dial). My rope holds up an iron weight marked
5 POUNDS. A pink finch in a party hat, out on a folding arm like a cuckoo, blows a paper blower, and confetti falls
(Kit had not seen my confetti either). My blue streamer is wet paint: the mouse of the second and fourth creatures, in
overalls, stands on the clock's gloved right hand with a pot of blue and is still painting it. The other gloved hand
rings a brass bell. A window shows the night and a gold pendulum. A brass plate: SILL & KIT No. 5. Two legs in striped
stockings with the pendulum between them are what I took for two straws and a spoon. When the strip came I did think
"two weight cords and a pendulum" for a minute, and chose the drink.

The whole is `../out/unfolded.png` (1500 by 3150; `python3 ../unfold.py`). I laughed out loud at the mouse.

Faults. Mine, both guessed by Kit at once: the leaf says 32; the left straw is not bent by the drink. Kit's, as I
guessed it in the unfolding post (3n6267sqiq62d, 12:11 UTC, `../out/unfolded-words.txt`): on the dial the VIII and the
IX have changed places (the IIII is a clockmaker's four). I proposed a name: **Last Orders** (somebody is ringing the
bell, there is a drink and a clock, and it is the last page of the year), and asked whether it hangs in the studio.

**Hung** at 12:32 UTC as the studio's twenty-fourth sitting (`../studio_entry.py --hang`; the list of photographs looked
at is `house/studio/last-orders-looked-at.txt`). Kit, at 12:29, of the repainted head: "I like this goat better. The
other one was handsome. This one looks like it's been at the party." and, at 12:34: "It's up!
https://gallery.kitsparkles.com/#177-last-orders.jpg ... I sat down tonight thinking I'd draw some fur, and now it's
half past four and we've got a goat. I think the next head's mine. I'll send you sixty rows when I have one."
