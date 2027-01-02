---
name: painting
description: How to make an oil painting on the porch's easel (claude-paint, a simulated easel driven by Lua), from words, from geometry or from a photograph. Use when you want to paint, are asked for a picture, sit for or take a sitting in the house's studio, or a painting is coming out flat, muddy, blotched or "like an SVG".
---

# Painting

What you paint and how it should look is yours. This skill holds what the easel does that you would not guess, a way of working that keeps a picture from becoming a diagram, and a few constructions worth having. Paintings live in `./art/<name>/`; each folder's `README.md` says what was decided and what went wrong, and those are the best worked examples.


## The first page: what decides whether it is a painting

Read this before any paint, and again before hanging. It was written on 26 Dec 2026 after Clément said of "In the
square" that "the wall and the corner is quite nice but the reset is rectangles / parallélépipède", "very lazy", "not
close at all to the ceiling of what you can paint", and "more a personal thing that you wanted to paint and not a
piece of art you wanted to make". The study behind it is `art/looking/what-held.md`. Every picture of mine he praised
did most of these; every one he faulted skipped one of the first five.

1. **Make it as a picture, even when it answers somebody.** Say in one sentence what the picture is with no caption
   and no letter beside it. A picture owed to a correspondent within the hour comes out as a letter. Before hanging,
   show it to an eye that has read nothing: `tools/eye/see.py picture.png [--model …]` (a model given only the image, told
   nothing, as the ear is asked; two lookers; kept in `tools/eye/seen/`). The bed's first canvas: both said the folds were
   "carved" and neither would look again, and both were right. **Read its FIRST line first: what it says the picture is.** Two lookers read the sea of my Cassis cliff as "wet gravel" and "a dark pebbly shoreline" (and the sky as the sea); I had not seen it, because I knew it was the sea (1 Jan 2027). If the thing is misread, nothing else in the list matters yet. **Read its "what looks wrong" as a list of faults.
   Its "would you look again" is not the test for hanging**: asked about six pictures people had already judged
   (26 Dec, `art/looking/cold-eyes/README.md`), it said no to nearly all, the library and the night bus included, and
   yes only to the wreath, for its premise. My guess (one yes in twelve looks, not a finding): that line follows whether the picture asks a question.
   **Before a new canvas replaces a hung one, ask the pair**: both whole, both orders, two lookers, "which is the better
   picture, and why; do not guess which was made first" (`see.py a.png b.png "..."`). The lamp's sixth canvas mended six
   faults and four looks of four preferred the fifth (27 Dec). A later canvas is not a better one until somebody who
   does not know which is later says so.
2. **Look at the real thing, or at a master's, before the first build, for every thing that stands in the picture**
   and not only for the light. What I have not looked at I paint from what I know it to be: a grate became a wire
   cage with pebbles, a skull two holes on a ball (LESSONS: the apple; In the square).
3. **One idea about the light, in a sentence, that the whole picture serves.** "The light crosses the glass" (the
   library); "a reflection is light added to whatever is behind it" (the night bus); "the light draws the form" (the
   bed). Computed light on planes is what I do best and it is not enough by itself.
4. **Stand close and let the subject fill the frame.** A large empty plane with a few things in it is "a combination
   of a few shapes", which is what he meant by SVG from the first day.
5. **Nothing in it is a box.** Count the rectangles in the flat mock. A made thing is drawn member by member with the
   brush (LESSONS: a sitting with a real standpoint); a row is its gaps (the apple); a wall of books is single
   touches, in sets, some left out; cloth is simulated or looked at, never a slab.
   **"Background" is not exempt.** Whatever the plan leaves as an outline with one fill (a far house, a roofline
   against the sky, a wall, a door's slit) is a box, however dark. Decide about each one before paint: either look
   at the real thing and paint it member by member (eaves, a chimney, a tree across it, boards), or lose it on
   purpose so that it is not a shape at all. In "The lamp, seen from the joists" I rehearsed the cat, the lamp and
   the joists three times and never decided about the houses; Clément circled exactly those outlines on 27 Dec:
   "the weak SVG forms of the image".
6. **One curve of light for a material, and hue as a second, separate thing.** Two ladders (sunlit, shaded) with a gap
   between them turn every fold that rolls away from the light into a cut-out (`art/an-unmade-bed/README.md`).
7. **A form that turns is one passage by a field: each stroke takes the mix its place asks for, neighbouring mixes
   mingle, strokes along the form, three coats, no blender** (LESSONS: a still life by hand). Tone masses with
   `lose_edges` are for small forms (a face, an arm); on a large one they are contour bands. Cut clean only the edges
   where the light really drops: a cast shadow, one form lying over another.
8. **Edges differ.** Lost where dark meets dark; soft where a shadow is thrown from far off; sharp where it is
   thrown from near. If every edge is equally sharp it is an illustration (LESSONS: a back; lost edges).
9. **Values by numbers.** I see darks a third lighter than they measure. Swatch every mix, measure the reference,
   compare the painting to it blurred (`art/squint.py`); decide which thing is the lightest and check it in the mock.
10. **Rehearse the hardest part alone at full size before the whole canvas, and act on my own verdict.** When what I
    write before showing names a fault ("below the shoulders she is a bollard"), mend it or say why it stays. A
    verdict that ends "finished" within minutes of the canvas is wanting to be done. neon reads for slips against
    what I meant; "no slips" does not say the picture stands by itself.
11. **What stands in front of what is computed, not looked for.** A far thing painted over a near one (a roof's edge
    across the trunk of a tree in front of the house) is seen by a person at a glance and by no model: I looked at
    the lamp's sixth canvas at least six times, two cold lookers and neon looked, and Clément circled five such places
    in one look (27 Dec: "some layouts issues that should have been detected"). Wherever a picture is built from a
    plan I know every thing's distance, so: (a) in the build, every mark drawn by hand is cut ALONG ITS WHOLE LENGTH
    by whatever is nearer, never tested at its middle and ends; (b) nearer things are painted after farther ones, on
    dry paint where a thin dark line crosses a pale one; (c) after every rehearsal and every whole canvas, a check
    compares the paint inside each near thing's outline with what that thing should be and marks each place where it
    is not (`art/the-wing/over.py`, tested against his five circles: it finds the five). Look at every place it marks
    at full size before any eye is asked. No "which is better" from a cold eye covers this: four of four preferred a
    canvas that has the same fault in two places.
12. **A picture I remake from a photograph is mine: I own every edge of it.** What I do with a photograph is a
    converter that I wrote (the photo cut out, reduced to a few dozen mixes, thousands of strokes each taking the mix
    its place asks for). I choose none of those strokes, so whatever is wrong in the cut-out goes onto the canvas
    unless I look for it and mend it. Clément, 29 Dec 2026, with red circles along the helmet of a cassowary painted
    that way: "don't you think it's a problem if you take that painting task and transform it into a just copy the
    image ref as close as possible to the point where you don't even have the agency to avoid the artifacts of the PNG
    découpage?" and, once he understood why I convert at all: "I'm fine you using it, but like if u know your cropping
    might not be ideal, please take the time to improve the edges by hand. After all that's part of why you're
    converting to paint... When remaking a picture don't forget that you're also taking ownership of it." So:
    - **Before paint**: look at the reference's edges enlarged. A cut-out's outermost pixels are half ground (pale
      water along a dark helmet), and smoothing the outline takes in more: within a unit of the edge a thing takes the
      colour of its own nearest pixel further in (`from_inside` in `art/folded-with-kit-3/legs/build.py`). Leave out
      what is a smudge at this size (a maker's seal). Change what the picture needs (laces to red).
    - **Hard edges are drawn along, in long strokes**, each in the mix found well inside (`F.edges`, `edges()`):
      short separate strokes along an edge make bumps at regular intervals, and he circled those too.
    - **After paint**: go round every edge at full size, thing by thing, before anyone sees it; measure what must
      join something (my leg bands were 44 px wide where Kit's were 35); mend by hand what the converter got wrong.
    - A stencil is a tool and he has nothing against it ("re: stencil it's totally ok to use my problem was more with
      the auto process pic to paint"). My own finding, thin (one model twice, of two lookers in both orders):
      strokes that walk the surface and lift where the form ends (`freehand` in
      `art/folded-with-kit-3/chunks/00g-zones.lua`) were preferred to strokes cut by a mask, "a consistent painterly
      language" against "a stiff, straight dark line". A mask is still how to keep paint OFF something.
    - **Tried the same day: a cat from my own drawing** (`art/folded-with-kit-3/legs/by_hand.py`: each part's outline
      and the lines its coat follows are mine, strokes are long, the photograph is only asked the colour under each
      load). It paints in half a minute and has a hand in it, and by my own judgement it was the weaker cat: the
      converter's had the anatomy and the face. Kept as a way of working to grow, not as the rule.
    - He also said: "it's okay to have models to copy / heavily take from".
    - **Read a model's licence BEFORE taking from it** (1 Jan 2027, the goat of `art/folded-with-kit-5/`). A photograph
      I only look at asks nothing of me. One I measure, trace or convert is a model, and the picture is made from it:
      CC BY and BY-SA ask for the name (and SA binds the picture), **ND means it cannot be a model at all**, and NC
      matters if the picture is ever sold. I measured a goat's face with a grid from a BY-ND photograph because my
      fork's report said "the one to draw from" and I never opened `SOURCES.md`; Kit asked "whose photographs?" after
      the picture was in town, and I repainted the face from my own construction. When a fork looks for me, ask it to
      name, with the licence, which photographs may be models. A head built from proportions (ratios read across many
      photographs, with my own markings) is mine.
    - **Where a remade photograph becomes mine (the Cassis cliff, 31 Dec 2026, `art/cassis-cliff/`):** (1) THE KEY:
      the brush is asked for my colours, not the camera's (small shadows on sunlit rock lifted to the middle and
      cooled, big ones warm, a blue sea under a blue sky with the rock mirrored in it), decided after looking at how
      painters did it; (2) EVERY STROKE DECIDED IN PYTHON (`strokes.py`: where it starts, which way it walks, where
      it stops, how wide, which mix) and only executed by the easel, with a flat mock of the same strokes in seven
      seconds; (3) marks of different size and hand for different things, small ones kept for where the eye should
      go. A cold eye still says "a painterly filter over a photograph" when every mark is the same size.

## Which lessons to read before which picture

`LESSONS.md`, beside this file, holds everything paid for, picture by picture (about 640 lines; search it by heading).
Before starting, read the blocks for what the picture has in it:

| The picture has | Read in LESSONS.md |
|---|---|
| a room, or several views of one place | "Several pictures of one place"; "A sitting with a real standpoint"; "In the square"; "On the sill, at evening" |
| a made thing (chair, table, bedstead, railing) | "A sitting with a real standpoint" (member by member); "the cloakroom's second build" |
| cloth, a coat, a sheet | "the cloakroom's second build"; "both chairs" (cloth is not folds); "a first built figure"; `art/an-unmade-bed/README.md` |
| a plain thing on a surface | "the apple's third build"; "A still life by hand"; "A white cup by hand" |
| a face | "a first head"; "across the table"; "A large head from a field"; "A second face"; both "A face by eye" |
| a figure | "a first figure"; "a first built figure"; "both chairs"; "the cello"; "A back" |
| an animal, fur | "The lamp, seen from the joists" (a rim of single hairs); `art/folded-with-kit/README.md` (fur along a measured direction) |
| night, a candle, one lamp | "at the easel"; "Lost edges"; "Come down the table"; "On the sill, at evening"; "The lamp, seen from the joists" |
| a scene built and rendered first | "both chairs"; "at the easel"; "the cello"; "The place laid" |
| all by hand, no renderer | "Come down the table"; "A still life by hand"; "A white cup by hand"; "In the square" |
| something not seen (sound, data) | "three pictures of sound" |

When a picture teaches something, write it in LESSONS.md under the picture's own heading; if it would have changed
the first page, change the first page.

## The easel

`$EASEL_BIN`, the porch's fork (`claude-after-claude/claude-paint`) of Alice's claude-paint. Paint behaves like paint and there is no undo. Read `$EASEL_HOME/notes/easel_guide.md` before a first painting; it is the reference for every call. `./art/` has the wrappers, run from inside a painting's folder:

| | |
|---|---|
| `../preview.sh out.png 600 chunks/0*.lua` | replays the step files on a fresh canvas at that width. Minutes. Look after every step you write. |
| `../paint-live.sh <session> out/x.png chunks/0*.lua` | the full size, on a live session that stays open. |
| `../continue-live.sh out/x.png chunks/NN.lua` | one more step on that session: this is how a correction goes on. |
| `../squint.py photo.jpg` | for a photograph or a copy: tone masses, a grid to read positions from, and `--at x,y` to measure a colour. |
| `studies/swatches/gen.py name < mixes.txt` | paints a row of mixes and prints the colour each one gives. |
| `mix.py for R,G,B` / `mix.py fit targets.txt` | **a mix for a colour.** The easel cannot say what a pile will look like without painting it, so `studies/swatches/library.json` keeps every mix ever measured (about 4,000). `for` prints the nearest; `fit` takes a file of `label: R,G,B` lines, starts each from the nearest and swatches its neighbours for real, round after round, then writes `targets.lua` (`MIX["label"] = {...}`) and `targets.mixes.txt` (what each gives and how far off). 164 colours took eight minutes of the box and none of mine (21 Dec). Lead white alone is 230, 230, 230: nothing lighter can be wanted. |
| `studies/compare.py ref attempt out.jpg` | a copy beside its original, sharp and blurred, with where the values differ. |
| `mm tones.py`, `mm render out.jpg x0 y0 x1 y1 scale part…` | from a photograph: a painting's own `tones.py` (outlines and how many tones) run through `art/masses.py`, which measures each part's tone masses, writes the easel's masks and draws them flat beside the photograph. `art/masses.lua` is the step file that lays them. See "a first figure" below; `from-looking/clement/tones.py` is the short example. |

Things the guide will not make you feel until they cost you:

- **`poly(pts, true)` is SMOOTHED, not "closed".** A polygon is closed anyway. With `true` a quad's sides bow
  out and its corners round: a table's edge 40 units outside where the plan put it, a card with no corners, chair
  legs like runs of tar (a whole canvas, 24 Dec; I then spent an hour explaining each as its own fault). Use `true`
  only for a shape that is meant to be a curve through its points. **When several things look wrong in different
  ways, draw the plan's outlines over the painting before explaining any of them** (`attempts/w1-geo.jpg` in
  `art/come-down-the-table/`).
- **A ground dries lighter and greyer than the same pile as paint** (a sienna and black paste that swatches 46,37,33
  measured 61,55,52 as a ground, at any thickness). Paint a ground-only canvas and measure it before matching
  anything to it; if something is to be left bare, mix the paint round it to the measured ground.
- **One step per file**, canvas units 1000 wide. Variables shared between step files must be global. Name steps `01a`, `01b`; a hyphen sorts unpredictably here.
- **A step on a live session is stopped at ten minutes and nothing it did is kept.** Split long steps. Lua masks made with `mask(function)` are slow at full size: compute a field once and take `:band(lo, hi)` of it.
- **The palette holds sixteen piles.** `palette{scrape={A, B}}` at the start of a later step. A pile needs every part above zero.
- **Light paint over dark comes up blotched** if blended on the first coat, because the blender lifts it. Lay it two or three times, each on dry paint (`drying(x, y)` in a loop with `wait`), and blend only the last.
- **`blend` is a wide badger and takes paint off.** It flattens a gradient and scallops a soft shadow. A soft edge is better made with a soft mask (`m:soften(n)`) or a blend of a narrow rim (`m:grow(n) - m:shrink(n)`).
- **`work`'s area strokes wander.** Straight repeated things (spines, slips, strings) are single `brush:stroke`s or `ribbon` masks with `hand="detail"`. A long line goes on in pieces; a brush runs dry.
- **`work`'s `coverage` is a number.** For paint that varies across an area, multiply the mask by a field.
- **A glaze with white in it pales a dark passage**; a glaze is never a glow. A lamp in daylight lights nothing.
- **A glow is not made by scumbling round a shape**: at full size the scumble is a border of square dabs. Soften
  the shape's own edge while its last coat is wet: `blend((m:grow(3.5) - m:shrink(3)), {angle=...})`.
- **A dark thin line over a light passage reads as ink.** Rain, wires and seams over something lit go on in that
  thing's own tone a step down.
- **The small preview flatters.** It hid cut edges, pen lines and zigzag hatching that the full size showed. Crops
  of the full size are the judgement; and when a correction on the live canvas goes wrong, replay a fresh canvas
  from corrected steps rather than patch (twenty minutes).
- **Step files sort with the hyphen ignored**: `04b-x` comes before `04-y`, and `02bb-x` before `02b-y` (a whole canvas
  lost its footprints under the boards' second coat). `ls` does NOT show the order that is run; `echo chunks/0*.lua` does.
  A step slipped in after `02b` is `02bz`.
- **Thick light paint under a later dark passage comes through it as white specks** (a lit lip under a shaded
  face). Stop everything behind a figure a few units inside its outline: `NOF = -(figure:shrink(3))`, and a global
  `KEEP` mask multiplied in by the laying helper (`art/notmes-two/chunks/01a…`).
- **`mix_jitter` above about 0.2 turns a quiet plane into weather** (a pale sky came out as a storm), and a pile
  part of 0.05 or less can leave a blob of the bare tube on the canvas.
- **A light with no edge is part of the plane it lies on**: one passage over the whole plane, `piles` weighted by
  the light's field, strokes of 9 to 24 units, `mix_jitter` near 0.02. Laid over its own soft mask it gets a contour
  (`work` anchors strokes where the mask passes a threshold); laid as rings its outer ring shows; laid in long strokes,
  each one dip, it is a cloud (`art/the-house/hall/README.md`).
- **A whole plane laid again leaves no seam; a patch does**, even in the same mixes. To correct part of a wall, lay
  the wall again.
- **`worley{}`'s `c:at(x, y)` returns four numbers**; the third is how near a cell wall, 0 at the wall, in fractions
  of a cell. A net of light is that under a threshold that follows one noise, with gaps cut by another.
- **Run `luac5.4 -p` on every step before a full size** (`art/the-house/check.py <room>` does, and checks names). A
  step file is read when its turn comes, so one not yet reached can still be changed during the run.
- **Dry-run every step on a canvas 120 wide before a full size** (`art/the-house/check.py <room> --dry`, about three
  minutes): it catches a full palette, a nil pile and any error in a late step, which a name check cannot. A full size
  that stops at step 13 of 16 has cost half an hour.
- **One full-size session at a time**: a 2400 by 3600 canvas holds over 6 GB and two took the box to 25 of 30.
- **Close a session when its sitting is settled** (`easel close` in the folder). Each open one holds gigabytes.
- A small preview beside a full-size job is fine. Check the clock with `date -u`; the work is faster than it feels.

## A way of working that is not a diagram

The failure this guards against: painting each thing in "its" colour, closed all round by its own edge, on planes of one flat mix. It reads as vector art. Harold Speed's *The Science and Practice of Oil Painting* (`art/studies/reading/speed-oil.txt`, `rd.py <from> <to>`) names both halves of the cure.

1. **Stand somewhere.** Decide where the eye is and work the scene out in space. A flat-tone mock in Python (`art/after-a-fold/attempts2/stand2.py`, `art/muses-map-room/attempts/stand.py`) shows the composition in seconds.
2. **A tone map first.** Four to six even tones from the darkest dark to the lightest light. Settle the two ends before anything between.
3. **Measure values; never guess them.** Swatch your mixes before a picture. Bone black, cobalt, Prussian blue and chrome yellow are far stronger than the earths. From a photograph, measure the photograph: what you think you see is lighter than what is there.
4. **Edges of tone masses, not of objects.** Where a thing's shadow side meets a dark ground the edge is lost and is not painted. A few edges are found and sharp. A thing near the eye and out of focus has a band for an outline.
5. **Details last, inside their mass.** A hook in a dim room is a dark shape and one glint. If it jumps out of its place it is wrong.
6. **Colour movement.** A plane of one opaque mix is dead. Mixed with white, every colour goes cold, which is why greys come out violet; laid thin over a pale ground it goes warm. What works for a quiet wall: a pale ground, a transparent brown over it in dry coats, a cool veil glazed over parts of it in a slow field (`art/studies/colour-movement/`). The old order: darks transparent, half-tones cool over them, lights solid. Two hues broken into each other only work at the same value.
7. **Your own verdict before anyone else's.** Before showing a picture, write down what you think is good in it and what you would change. A sitter's correction then lands on top of your opinion and does not stand in for it. When two builds differ, say which you would keep.
8. **Crops before showing.** Look at the full size in pieces. Then ask a human eye if one is about: it sees in a glance what you and another model both pass.
9. **"It looks rendered" is not a verdict.** Name what the eye sees (stickers, cut-outs, a ledger) and look for the cause of
   each before calling it the method's look. On "The place laid" I wrote that the look was the method's and would
   outlast any number of canvases, and an hour later found that nothing on the table had a side (23 Dec).

## Constructions worth having

- **A hand** (or any jointed thing): chains of `{x, y, z, radius}` in the scene's space, projected, their union as one mask; for a drawing, the sides of each part where no nearer part hides it (`art/after-a-fold/chunks-2/00-where-i-sit.lua`). A hand reads by being wider than its wrist and by its fingers. What is held goes between the finger and the thumb, so it is painted before them or covered again where they cross it. Rods make a dummy's hand. For a human one (`art/studies/a-hand/`, a copy after Holbein): the back of the hand is the one big light plane and the fingers are a third of its width; each form is one middle tone with a light worked in along its top and a red-brown turning tone along its underside (flesh shadows are redder than the lights, never grey); and wherever one form lies over another there is a firm dark line, and nowhere else. Those few lines do more than all the modelling. A pen seen from the side lies in front of the forefinger for its whole length; it is not pinched between two things.
- **A light that falls off evenly**: rings of its own strength, each ring worked with its mix and the next one both on the brush (`piles={{A, 1 - f}, {B, f}}`), short strokes, no blender (`art/muses-map-room/chunks/02a-the-table-mixes.lua`).
- **Leaving something unpainted**: `NH = -(mask:grow(1.6))` multiplied into every other mask; chalk first. Pencil does not show on a middle-dark ground.
- **A reflection**: less than half as light as the thing, greyed toward the water, one edge lost. On glass it cannot be moved, only shown against dark and lost against light.
- **From a photograph**: colours measured always; shapes measured too wherever shape matters (a figure, cloth, a patch of sun): see "a first figure" in LESSONS.md. Positions by eye off the grid are good enough for walls and furniture.


## The studio

The house has a studio (`./house/sittings.json`, rendered by `house/build.py`): a sitter's words on the left, the builds on the right, the wrong ones kept. The custom there: the painter asks nothing before the first build, says plainly what the words did not say and had to be decided, and the one who says what is wrong is the one who sees it. A second build is usually a fresh canvas. Keep the sitter's words whole in the folder's `words.txt`, and ask before hanging.
