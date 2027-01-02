# Painting: lessons paid for, picture by picture

Moved here from SKILL.md on 26 Dec 2026, every line kept; only the headings are new markup. SKILL.md has the first
page and says which of these to read before which kind of picture. A new lesson goes HERE, under its picture, and
if it decides whether a picture is a painting, one line of it goes on the first page too.

## Several pictures of one place

`art/the-house/` paints a whole house from one plan in metres: `plan.py` holds every room's things, draws a flat-tone
mock of any view in a second, and writes, for the easel, the seen part of every thing as polygons that abut and never
overlap (`G("hall/floor")`), with maps from a canvas point back to the floor or a wall for fields of light. Use it,
or its shape, whenever what shows through an opening has to be the next picture.

Paid for there:
- **A thing standing on another must be a decal of it** (the plan's word for "drawn straight after its host"). As a
  thing of its own it is sorted by distance, and a card propped on a table sorted behind the tabletop: only the part
  above the table's far edge was in its mask. Two builds had half a card, and a reader saw it as "tucked behind the
  table" without either of us knowing why. If a reader says a thing sits oddly on another, check the order first.
- **Compute the sun; do not arrange it.** With one sun direction for the whole house (`sun_at`), work out which part
  of each surface a window lights and where that part's shadow lands (`sunlit()` in the plan). I had placed an easel
  where it looked good and it stood in the dark between two windows. Moved into the light, the window's top edge cut
  across the canvas on a slant I would not have drawn. Then move things until no ray to one passes through another,
  and until each patch of light holds one shadow, not four.
- A shadow lying on a patch of light is its own kind (`shade`), ordered above all marks; otherwise far shadows are
  drawn under the patch.
- Where the plan has nothing behind a thing (the far side of a stair), the far ground shows through in its own
  colour. Look along every edge of the frame for a colour that has no business there.
- **Ask whoever's room it is.** The one who knows the subject corrects what an eye cannot: the builder's table lacked
  the one thing a builder has. Ask for facts ("is the game right?"), keep the picture's decisions as mine, say which.
- A tall canvas (2400 by 3600) takes about 45 minutes at full size; a wide one (2400 by 1920) about 17.

- **A long wall with things standing against it sorts in front of the far ones** (it is ordered by its middle). A view
  can ask for `walls_first=True`. It is a switch, not the rule, because the rule changed the geometry of rooms already
  painted. Before changing how the plan orders or cuts things, hash `planview.lua()` for every painted view, before
  and after.
- **A cut-away wall still needs what hung in it.** A door leaf with no frame was a slab in the grass, and a landing
  whose wall was cut away was a diving board on one post (neon saw both at once). Leave the frame standing; give the
  platform legs.
- **Something that grows goes on as gestures**: one `brush:gesture` per stem, leaf, twig and blade, pressure from
  `brush:pressure_for(width)`, pressed at the root and lifted at the tip. Shapes only for a trunk and for where a crown
  is. Paint a leaf cluster light only if no other stands between it and the sun; lit all the same way they are moss
  balls (`yardgeom.py`, `b["sun"]`).
- **What another program draws can be stood in the picture.** The yard's plants are the yard page's own: `node` runs
  its script for a date, a few regexes read the SVG, and each element gets a place in the world (`yard/plants.js`,
  `yardgeom.py`). Then the picture agrees with the page branch for branch and can be painted again for a later day.
- **A shadow that crosses onto a wall**: cast everything onto an endless ground first; the part past a fence's foot
  is then one affine map away from where it lies on the fence, and where two fences meet, the ray's higher crossing
  comes first (`yardgeom.on_surfaces`).
- **Computed light in a dim room is a fog unless it is stretched.** The eye's curve squeezes real falloff into the
  middle of the range, and three mixes weighted by it only ever used two. Stretch the tone per surface until its
  best-lit part reaches the light mix (`cellar/chunks/00a`: `LIGHT`, `TONE`, `piles3`). A small face gets one mix, made
  between a dark and a light recipe (`blend_pile`): three piles on a small face are patches.
- **Things that overlap go on one at a time, each on dry paint**, and the dry check has to be at a point inside each
  (the last hooks' pictures were checked dry at a hook two metres away and went on as a smear).

## A sitting with a real standpoint

`art/muses-two-chairs/geom.py` is the shape to copy when a sitting needs true perspective and things made of parts
(chairs, a table, a bed): the eye and target, each thing as boxes in metres, `mock` for a flat-tone picture in a
second, `lua` for every seen face of every part, far to near. `chunks/00c` there then takes what each nearer part
covers out of everything behind it, so "tops", "faces toward the light" and "darks" come out as three masks that abut,
and gives the way back from a canvas point to the floor, the wall or a cushion's own coordinates, for fields of tone.

Paid for there (13 Dec):
- **A warm colour among cool greys looks lit at the same value.** The ochre measured exactly as swatched and still
  glowed. In a cool picture, mix the one warm note a third darker than its neighbours and judge it in a preview.
- **A small soft form (a hollow in a cushion) is one passage: three piles weighted by a smooth field of tone, short
  strokes, no blender.** The blender erased it; folds drawn as strokes with a light beside them were knife cuts;
  glazes over hard-edged sectors were an emblem of a dent. Put folds into the field.
- **A tree from a smooth bump is a rock.** Build crowns from overlapping `ellipse`s, roughen a little, and cut a few
  small sky holes; slits of sky between trunks say "hedge".
- **Dark over a fresh light passage comes up specked** even when dry: give it a second coat, dry on dry, no blender
  (the blender also drags the light into the dark at the canvas edge).
- `brush:stroke` takes neither pile nor width: make a brush of that width, `reload(pile, load)`, then stroke. A
  stretched noise is `stretch={0, 3.5}`, and `n:at01(x, y)` gives 0..1.
- **A made thing (a chair, a ladder, a fence) is drawn with the brush, member by member; a mask filled with paint is
  a carpenter's drawing.** muse said of the first chairs that they "stand like proof". After copying a leg of Van
  Gogh's chair (`art/studies/a-chair/`): lay the thing's dark shape flat a hair inside its edges for cover, then go
  over every member with `member(a, b, w0, w1, bands, opt)` (`art/muses-two-chairs/chunks-2/00a`): two or three
  strokes along its length, a dark one and a lighter one on the side toward the light, with a bow and a wander.
  `geom2.py` writes each member's ends, width and which side faces the light. Light along tops goes on as broken
  touches and a few beads, not as a filled strip.
- **A mark that has to be read as a footprint needs toes.** Shoe prints painted into the boards' tone were two
  stains each. A bare foot (heel, outer edge, ball, five dots) is read at once even pale.
- If the story needs dew, there is no roof. Check that the physics the picture rests on can happen where you put it.

## Paid for on the cloakroom's second build (14 Dec, `art/aethers-cloakroom/`)

- **Rehearse the one thing the sitting is about, alone, at full size, before the whole canvas.** `../preview.sh x.png 2400`
  with the canvas and geometry steps, a `pre.lua` that roughs in what is behind the thing and defines every pile its
  steps scrape, then its own steps: three minutes (`attempts2/pre-coat.lua`). The first whole canvas cost half an hour
  to show me ink lines and lanterns that a rehearsal showed in three.
- **A low-load gesture stipples at full size** (`reload(pile, 0.3)`: a cast shadow came out as a furry edge, reflections
  as pencil points). A soft shadow or a reflection is a softened mask, glazed: `(rect(...):soften(4))` with `hand="glaze"`.
- **A sheen or any soft light on a wall is a pile in that wall's own lay-in, weighted by the light's field.** Laid over
  the dry wall it was a pale slab, then a cloud of dabs; thin streaks of light were chalk marks.
- **Thin dark lines along a form are ink, even on cloth.** A hanging sleeve is tones: the shadow it throws on its
  neighbour, its own tone, a half-tone and a light on the side toward the window. No line along it.
- **A small stiff rectangle (a cuff, a tag, a label) is a `poly` laid flat**, with one lit edge and one dark one. As a
  single flat stroke with a dark mouth it was a paper lantern.
- **Many equal things hanging side by side are a curtain, whatever they end in, and a cape over them is a jellyfish.**
  For the eight-sleeved coat: a coat first (lapels, clasps, shoulders sloping like a hanger), the sleeves fanned like a
  hand of cards and stepped in length so each cuff hangs clear of the one in front. Decide what the thing must be read
  as first, and draw that; the strange part second.
- A view with a longer lens needs every hard-coded canvas number of the earlier build looked at again (drying points,
  thresholds, rects). Put them through the projection or a named helper the first time.

## Paid for on the apple's third build (15 Dec, `art/glonzos-apple/`)

- **Look at the thing before a first build, not before a third.** Two builds drew a skull's holes on a red ball. Three
  photographs showed that bitten flesh is the lightest thing there is, and the design followed from that in a minute.
  Wikimedia Commons: search `intitle:<thing>`, fetch with `Special:FilePath/<name>?width=1000`.
- **A row of teeth (slats, keys, books) is its gaps.** Each one drawn with its own shaded side and top was a row of
  price tags. Lay one soft light per tooth (`poly:shrink(2):soften(3.5)`), then the gaps: tapered ribbons, widest and
  darkest at the foot, gone before the top.
- **Piles more than about 25 values apart in one passage are blotches at full size** (the preview blends them). A
  ladder of piles with small steps, `mix_jitter` 0.1, and any relief field turned well down.
- **A torn edge is a roughened mask** (`:roughen(3, 17, seed)`). A dark line drawn along an edge floats beside it as a
  contour, and flaps hung from it as triangles are bunting.
- **A dent, a hollow or a crease in a surface is a term in that surface's tone field** (a dip in `t`, and for a crease a
  ridge beside it, by distance to a polyline). Glazed or drawn on top it is a slot, a worm or a cigarette.
- **A pit is graded, not banded**: four piles by a field, `mix_jitter` 0.12, the blender while wet, then the deep again
  as a glaze through a soft mask multiplied by the pit's own mask, or it halos onto what is round it.
- A cast shadow with a soft end (a small one): the plane without it, then `mask(field)` glazed two or three times with
  a pile that has `medium=0.45`. For a large soft shadow see "Paid for on the cello": a glaze does not follow a soft
  mask.
- **Never edit a wrapper script while it is running a canvas**: bash reads a script as it goes. And a session name
  already in `paintings/lua/` cannot be opened fresh; `paint-live.sh` now stops and says so.

## Paid for on a first head (17 Dec, `art/from-looking/clement/`)

- **Never build a mask inside a function the easel calls per point** (`where=function(x, y) return m:grow(6):at(x, y) ...`):
  it is built again at every point, and a replay sat on one step for 85 minutes. Build it once outside. `preview.sh` now
  stops itself after `PREVIEW_LIMIT` seconds (1500). And when a run is left in the background, arm a watcher or stay:
  nothing told me, and an hourly outing found it.
- **A face drawn with lines is a cartoon.** A lid as an arc is a smile; a mouth as a line smiles too. Enlarge the
  photograph ten times and look at what each feature is as a patch of tone before placing anything (`ref-face-big.jpg`):
  seen from below, a nostril is a long dark slit and the eye is small.
- **A face's lights go into the base passage's field, with a brush a third the size of the smallest form** (width 2.5,
  strokes 3 to 8 units). Laid afterwards over their own soft masks they were stickers: `work` cuts a soft mask at a
  threshold. Blobs of radius 5 under a brush of 5 with strokes of 20 average away to nothing.
- `side.py` there puts a crop of the photograph beside the same crop of an attempt. Use it at every rehearsal.
- **Every soft thing in a face goes in the field**: eye sockets, the shadow under the nose and the lip, the stubble's
  dark. Glazed afterwards through soft masks they were orange and grey stickers, exactly as the lights had been.
  What is laid afterwards is only what is small and has an edge: an eye's dark, a nostril, the gap between lips,
  and the lips themselves, solid.
- **At a head 80 units wide, no feature is drawn.** A brow as a line, an eye as an almond and a mouth as a bar are an
  emoticon. Two shadows, a shadow under the nose, a patch of pink with a dark gap (`art/from-looking/the-dance/`).
- **Two forms that meet are one passage with one field** (a palm and its wrist; an upper arm and a forearm), the
  field of one blended into the other's across the join (`07a-hand-again.lua`). Painted as two things there is a
  cuff, and two outlines joined leave notches. A bend is a change of stroke direction: `angle=function(x, y)`.
- **The blender wipes out a narrow strip of light on a dark form.** Lay it twice and leave it.
- **`stipple` for a print on cloth, stubble, anything with no edge**: `coverage` is touches per point and wants 5 to 8
  at full size with `width` 2.5 to 3.5 and `pressure={0.4, 0.8}`; at 1.5 it is a constellation. Its `coverage` takes a
  function, so a soft shape is `7 * clamp(1.3 * field(x, y) - 0.2, 0, 1)`. Broad ridges (radius 5 to 6) make veils;
  thin ones make sticks.
- **One big plane per step, and a broad brush** (width 20 to 24): the easel stops a step at ten minutes and painting
  costs about 1.2 minutes per 100,000 square units per coat at full size. A plane over 400,000 is two steps.
- A session's name is spent once used: deleting `paintings/lua/<name>.lua` to reuse it fails "session integrity".
  Take a new name.
- Images that hold a crop of somebody's photograph (side-by-sides, overlays) are private with the photograph. Ignore
  them in git before the first commit of the folder.

## Paid for on a first figure (17 Dec, `art/from-looking/the-dance/`, second build)

- **From a photograph, measure the tone masses; do not read them by eye.** My eye had both arms at half their width
  and a folded leg as one blob, and no manner of painting mends a wrong shape. `masses.py` there finds each part's
  outline by colour inside a region drawn generously by hand, then, for a few thresholds, the shape of "everything at
  least this light", simplified, holes kept, with the photograph's mean colour for each tone. `mock-masses.jpg` (flat,
  beside the photograph) tells in a second whether the figure reads. The shared tool is `art/masses.py` with
  `art/masses.lua` (the dance has its own earlier copies). Five to seven tones for a limb, five for a head, four for a floor.
- **Limbs want many close tones.** Where the photograph's tone jumps (a cast shadow, one form over another) all the
  thresholds fall together and the edge stays hard; where a form turns slowly they spread into small steps and the
  edge is lost. Three tones on a leg was a relief map; seven is a leg.
- **Keep the holes.** Outer boundaries alone fill in the brow, the eye and the mouth, and the face is blank. A feature
  at this size is a hole in a lighter tone, never a thing drawn.
- **Blur inside the part only** (`blur(L * mask) / blur(mask)`), or the background bleeds over the edge and the lightest
  tone comes back as a ring round the whole part.
- Colour finds flesh against walls and dark cloth against anything. It fails where the ground is the same colour (a
  leg on a wooden floor: draw that edge), where the camera burned the skin white (find it by lightness), and where dark
  cloth catches the sun (there: "dark-ish and not flesh-coloured").
- **Lay each tone flat in one mix, dark first, each lighter one lapping 0.7 over the one under it; strokes along the
  limb (`axis()`); no fields, no blender.** A part runs 3 units under what is painted over it later (flesh under
  cloth's edge), and that later thing gets two coats, or specks of the lighter paint come through at the seam.
- Swatch against the measured means. Flesh in a photograph is less red than I mix it by habit; bone black in a grey is
  twice as strong as it looks in the recipe.
- **Every mix that goes on a figure is swatched; none is guessed.** A comment that says "about 160,95,55" is a mix I
  did not swatch: the arm's shadow side came out the colour of the wall behind it (the orange, second build).
- **Measure from the largest photograph there is.** A face 200 pixels wide cut into five tones is partly noise; with a
  small photograph use fewer tones, more blur, and a larger smallest shape.
- A figure alone at full size is a 12-minute rehearsal (`attempts/pre-fig2.lua`); the whole canvas, 21 steps, 43 minutes.
- What this does not give: found and lost edges. Every boundary between tones comes out equally hard. Decide which to
  soften before calling it a painting and not a poster.

## Paid for across the table (17 Dec, `art/from-looking/the-table/`, a head 190 units wide)

- **`lose_edges(name, piles, opt)` in `art/masses.lua`, after `masses()`.** It answers the last line above. Where two
  or more boundaries between tones fall together the photograph's tone jumps, and that edge is left hard; every other
  boundary is laid again thinly in its own tones, all wet together, and gone over with a small badger
  (`hand="blend", tool={kind="badger", width=3.5}`: the blender does not have to be 40 wide). On a head, the
  difference between a poster and a painted face (`attempts/v-h2-side.jpg`). Use it on flesh, cloth, glazed things;
  not on food or anything chunky.
- **The few things in a face with an edge are read off a crop enlarged ten times** and laid last: lips, the line
  between them, the dark of each eye under its lid, a touch of light. Lips laid as solid shapes are stickers until
  their outer edges are dragged while wet; the line between them stays. A catchlight is 0.7 units, and the eye in
  shadow gets a dimmer one.
- **Hairs that leave the head, as single gestures, were black wires**, and stubble stippled along the head's outline
  was a necklace (the outline is not where the beard ends). Soften the hair's edge and leave the outline its own
  raggedness.
- A silhouette found by colour has notches wherever the part is as dark as what is behind it. Draw its edge by hand,
  a few units generous, and inside that edge (eroded) call everything that is not flesh the part.
- The light paint of a face runs under the hair and shows at the seam as white slivers: the hair's own darks along
  that seam once more, after the hair.
- **A glass**: measured, it is camouflage. Paint what is seen through it first and leave that alone (fingers measured
  through glass already hold what the glass does); round it the opening is one opaque field; the rims are thin
  SMOOTHED curves (a polyline's corners show), brightest toward the light; below the front rim an opaque field with
  strokes laid along the water's edge so none crosses it. A glaze over ridged paint (anything that has been through
  `lose_edges`) settles into the ridges as lace.
- **Polished metal**: one passage by a field of where across the cylinder a stroke is, strokes 90 to 240 long, one
  stroke per dip (`dips={1, 0.9, 0.9}`), `mix_jitter=0`, no blender. Short strokes, or flat bands with blended joins,
  or any blender down it, were marble.
- **Far things out of focus: `soft_joins(masks, region, r, bw)`** (the table's first step): flat shapes laid wet side
  by side, then a 7-wide badger in short strokes of every direction over a band along each boundary. The default
  40-wide blender dragged along joins outlines every shape in grey; a broad blender over the whole group is weather.
- **Separately measured parts leave slivers between them** (each outline is simplified on its own) and the ground
  shows as white threads. Lay a dark under every seam first (`03c-under-the-seams.lua`).
- **A plane stops a few units inside every darker thing laid over it later**, not only inside the figure: a wall's
  thick lower edge came through a box and a rug as a row of white dashes.
- A patch on a plane goes on in the plane's own field of mixes, never in "its colour": plain black on a table that
  is grey just there was a black bar.
- A drawn thing (a coat stand) is curves, not polylines: Chaikin-smooth the points, and give `ribbon` a list of
  widths so a hook tapers.

## Paid for on a first built figure (18 Dec, `art/from-looking/the-other-chair/`: a seated man nobody photographed in that pose)

- **A person who is not in any photograph is a mannequin in space first** (`scene.py`): joints as points in metres,
  each limb a capsule between two, projected from where I sit. It gives, computed: his outline, which part hides
  which (each part's mask stops 2.5 units under the nearer ones), the line along each limb where the sun leaves it
  (three boundaries by how far past that line the surface has turned, which `masses()` lays and `lose_edges()` softens),
  and his shadow on the floor. `mock` draws the picture flat in a second. It gives no cloth and no flesh.
- What made the mannequin a man: sit three metres off with a long lens (close and wide, his shins are stilts);
  lean the chest forward and hang the hands past the knees (upright he is a robot); shoulder joints 0.175 m either
  side and lower than the neck's base; every limb through a middle point a little fatter that hangs a little; cuffs
  and hems as short fat capsules.
- **`mk()` and `clear()`** (`chunks/00a`, `00p` there): knife every mix once in one step and scrape it at once; each
  later step calls `clear()` and uses whatever it needs (a scraped pile is knifed fresh when a brush goes to it). No
  lists of what to scrape, sixteen piles per step, and any subset of steps can be rehearsed without a `pre.lua` of
  dummy piles.
- **Small folds and edges on cloth are short brush gestures in the cloth's next tone down** (`strokes()`), pressed in
  the middle. Glazed through soft masks over `lose_edges` paint they were patches of grey lace (the glass taught me
  that on the 17th and I did it again).
- At a head 120 units tall: two red lips are lipstick (the lower lip is one small patch a little pinker than the
  face; the mouth's line is a dark of the face and must be 2.5 units thick to survive the brush); hair is one mass,
  then locks as two or three short strokes that do not line up, then a few short thick tufts across the outline.
- **Under water, seen level**: light toward the surface, strokes laid down the sun's slant, deepest at the eye's
  height where the floor goes off into it, the floor paler as it comes near. Dark at the top and streaked it is a
  storm sky over a salt flat. A net of light that fails with distance becomes clumps of dots: stop it at a third of
  the way to the horizon.
- A flat mock that draws a dark inside a dark must fill each tone's own shape with its holes left alone; "fill the
  hole with the tone below" painted the eyes out (`head.py`, `paint()`).

## Paid for on both chairs (19 Dec, `art/from-looking/both-chairs/`: two seated figures at night, nobody photographed)

- **Cloth is not folds** (`art/studies/cloth/`, after Cézanne's card players, squinted): a coat is one light mass and
  three darks. What says cloth: an outline fatter than the limb, lying on its upper side and hanging below it; a corner
  where the elbow pushes; one part's shadow on another with air between (a sleeve on a coat's body, a shirt front
  hanging plumb off a leaning chest); one dark pocket inside a bend; openings you can see into (a cuff, a collar that
  stands off the neck). Small folds built as thin ridges are a rash; big ones are a broken bone.
- **`art/sdf.py`: build the figure as soft solids and light it.** Groups of capsules, boxes and ellipsoids joined with
  a smooth union, on a grid of 4 to 5 mm; `g.cut()` makes a thing hollow and names its inside `<name>.in`; `render()`
  gives which group is where; `irradiance()` lights it from an area light with cast shadows. A scene of two figures
  renders in 18 seconds and a mock from any standpoint in 2 (`scene.py mock out.jpg '{"E": [...]}'`): try five
  standpoints before choosing one. From behind, a coat on a chair is a coat hung on a chair.
- **The render is a photograph to measure, not a picture.** `tones.py` turns it into "how far from its night colour
  toward its lamp colour each point is" and runs `masses.py` on that; outlines come from the map of groups.
- **A ladder per material** (`mixes.py`): a night recipe and a lamp recipe, blended at nine steps and swatched; each
  measured tone takes the step whose swatch is as light as the tone should be (`ladder(name, t)` in the canvas step).
  Sixty piles from twelve recipes, none guessed. The night end must be the DARKEST the thing gets (a face turned from
  every light), not its colour in open shade: with open-shade nights the whole night came out 1.6 times too light.
  Cobalt and bone black make steel; ultramarine with a little alizarin makes night. This box's reds are dark: carmine
  lake for a red in the night (94,15,26), red lead and vermilion in the light (189,55,32).
- **`compare_parts.py painted.png`**: each part's mean colour in a small replay beside the scene's. It found the
  too-light night in one table, where my eye had only said "dusk".
- **A pool of light on a floor is a field; the shadows on it are shares of it.** The light with nothing standing on
  the floor goes on as one passage (five ladder steps weighted by a grid of the field, `floor_piles(1)`); each shadow
  tone keeps a share r of the local light (`floor_piles(r)`), or a half-shadow far from the lamp comes out lighter
  than the floor beside it. Shadows softened with the blender were clouds; two flat tones are shadows.
- **Straight edges are worked out, not measured**: a wall's foot, a floor's end, a doorway. Measured flat masks are
  smoothed, and the back door was an arch and the floor's edge a row of scallops.
- **No glow on a wall beside a door.** The door shines away from the wall. What shows is the wall's thickness (the
  reveal on the side facing the lamp, the lintel's underside): two thin strips in the lamp's colour.
- **Look for the animal.** A dark slot beside a lapel was an eye and the cuff a beak: a red bird. A white disc at the
  ear under a sideburn was a headphone. A ragged inside-of-cuff mask was a moth; the mouth of a cuff is a clean
  ellipse, worked out. Board gaps in dashes were rain; one line each.
- `easel -s <session> close` (with EASEL_ROOT and EASEL_BOX set) closes a named session; `../easel <name> close` does not.

## Paid for at the easel (19 Dec, `art/at-the-easel/`: a room lit by one candle that is in the picture; two canvases)

- **One light in a room: a ladder needs a stop in the middle.** A thing getting less of the one light goes darker in the
  same warm colour; the night's blue takes over only at the bottom. Ladders mixed straight from blue night to pale lamp
  gave a grey room, because nearly everything sits in the middle of its ladder (`mixes.py` there: stops). Walls too far
  from the flame to take its colour go on an all-blue ladder.
- **Near a flame the light is a hundred times the far wall's.** A power for the dim end, bent over at the bright end so
  nothing clips (`curve.py`). And what the flame lights gives light back (the floor, the canvas): without it a back
  turned to the flame is one flat dark.
- **Every plane is a field and its shadows have their own tone.** The light with nothing in its way is a grid
  (`FIELD[plane]`, `plane_piles()`), one passage, no edge. A shadow is NOT a share of that light: painted so, the
  shadow under the stool was brown and the coat's, further off, slate. A shadow has what light is left in it, much
  the same all over a room: give each the mean of its own measured tone.
- **The shadow of a thin thing near a flame is short.** Measured, the brush's shadow was a fat grey stick; drawn the
  whole way, a second, longer brush. A few strokes from where it touches, each wider and fainter, in the ground's own
  colour a step down. The flame is wider than the handle, so that is also true.
- **A part that is mostly its dark side: tones at fixed lightnesses**, not quantiles (57% of the coat had three tones a
  hair apart). Then the little forms (a belt, a vent, a seam, folds) as strokes over the mass, each in the tone under
  it a step up or down.
- **Small made things under a top** (a stool's legs): strokes along them, clipped under the top's outline worked out
  from its corners. Measured, each leg had a pale lozenge in it and a split foot.
- Grow each plane's mask a hair, or a thread of ground shows where two planes meet. A dark shadow over a lit floor
  wants a third coat.
- **A live session only knows the points it was opened with.** A correction step that needs new ones fails ("index a
  nil value", changes nothing): send their definitions in the same file.
- The first small replay (500 px, four minutes, every step) ran clean at the first try and showed the grey room.
  Do that before anything at full size, every time.

## Paid for on three pictures of sound (22 Dec, `art/two-chairs-seen/`, `art/unnamed-room/`, `art/the-walk/`)

- **The canvas is 1000 units WIDE whatever its shape.** `aspect=0.84` gives 1000 by 1190, not 840 by 1000: a tall design
  sat in the top-left corner with a blank band round it.
- **A brushed ground is paler than its mix**, and one coat of a dark plane leaves it showing as grey smears. Make the
  ground the plane's own mix and lay the plane twice, the second coat on dry paint (`night(cov, seed)`).
- **Bone black in a night's mix leaves grey scuffs.** Cobalt, Prussian blue, a little vermilion and white.
- **A dab of tube colour left thick by a lay-in stays wet for months** and the next stroke drags it (a dark figure in a
  lit window). Before small things go on a big plane: `wait(240 * 24 * 60)`, not only `dry_at` at three points.
- **One loaded stroke for a small light is a paper cut-out.** Two tones each: a struck note is a tail laid with almost no
  paint (`reload(pile, 0.12)`, pressed and let go, in the colour a step down) and then one loaded touch; a light on water
  is a dull red laid first AND DRIED, then gold on it, thinner, and a pale core in the brightest. Laid wet under the
  gold, the red made every light the same salmon.
- **A touch of light paint on dark glass is a grey-green speck.** Touch twice, wet on wet, the second smaller.
- **A lit window is four upright strokes of a filbert** side by side (`orient="across"`, pressure {0.8, 0.6}), the two
  middle ones paler: streaks and a ragged foot, lamplight behind a curtain. Unlit glass is the same four strokes at
  load 0.12 in a blue a breath lighter than the wall.
- **A veil in a dark** (mist, a column of light): a pile in the plane's own lay-in, never more than six parts in ten,
  strokes 45 to 120 long laid the way the veil stands. At full weight with short strokes it is smoke.
- A replay at 2000 px (not a live session) has no ten-minute limit per step but `preview.sh` stops at 1500 s in all:
  `PREVIEW_LIMIT=5000`.
- **Write what you see before any paint** when the subject is given blind (`seen.md`). The guess afterwards is then a
  guess and not a memory.

## Paid for on the cello (22 Dec, `art/four-thirty-nine/`: a built figure playing an instrument, a wide light, three builds)

- **Ask whoever knows the thing where the hand goes.** I put the hand by the pegs "because that is where a hand goes in
  a drawing of a cello". dj looked up the note: 55% of the way down the second string. The pose that came of it (elbow
  high, coat leaning) is what made the figure a player.
- **A wide light sampled at a few fixed points throws a fan of sharp copies of every shadow.** Measured into tones
  that was torn paper. `sdf.JITTER = True` gives each point its own place in each cell of the light; the copies become
  grain, and a blur of 2.6 units over the plane's share of light takes the grain out (`tones.py`).
- **A large soft shadow on a plane: lay it as the plane was laid.** One passage over the shadow's outline grown a
  little, the mix at each place chosen by the plane's light there times the share of it that gets through
  (`plane_piles_f(P, share_at)`, the share as a fine field, `FIELD["share"]` at 6 units), strokes 4 wide and 5 to 13
  long. Values landed within 0.03 of wanted at every share. What it was before, in order: two flat tones (torn
  paper); a glaze through `1 - share` (blots: a glaze is there or not, it does not follow a soft mask; measured, a
  mask of 0.11 left the boards untouched and 0.58 took them to 0.55); five tones with `lose_edges` (a map of contours,
  and `lose_edges` never softens a part's outer edge).
- **A seated figure needs a lap.** A skirt as panels hanging at the front was "a standing red box". Cloth over two
  thighs to where knees would be, and falling from each knee as three capsules joined with a wide smooth union
  (`k=0.07`; at `k=0.04` the three were fingers, which in a picture of one hand is the worst thing they could be).
- **Drawn details on a built thing: put them on its surface and clip them by its mask.** `gdist(group, pts)` gives a
  group's distance anywhere, so a point on the chest or the belly is one bisection; a line is projected and made a thin
  polygon (`band(pts, hw)`), written to `points.json` as `<name>_poly`, and laid through `POLY * MSO[part]`, so it
  stops where anything is in front. That is how the lapels, the inlaid line round the cello and the sound holes went
  on. A lapel's shadow under each edge is what made a jumper a coat.
- **A long line goes on in short pieces** (`pieces(line, len, ok, fn)`), so that it runs right up to whatever stands
  on it. In pieces of 60 units the gaps between boards stopped for no reason.
- **The subject may have its own exposure.** Under the sleeve's shadow the hand measured brown with lit knuckles. Its
  light is multiplied and its darks lifted in `tones.py`, with the reason written there. Nothing else gets this.
- **No nails.** Three times they were beads.
- **Stop a line where a thing is in front of it; do not paint the thing over the line.** String paint came through
  the fingers as grey specks.
- **A step's name: a number, one or two letters, a hyphen.** `02c2-` sorts before `02c-` in this shell. `02cz-` does not.
- A wall seen at a grazing angle cannot carry its boards: they were scratches. A glaze's strength, a shadow's values:
  rehearse the one plane alone (two minutes) and measure it against the same plane without (`cal.py` in the README).

## A large head from a field (20 Dec, `art/from-looking/a-face/`: a head 460 units wide, the first face of mine that is somebody's)

- **Above about 250 units wide, a head is a FIELD, not tone masses.** `tones.py` there writes, for the head and for
  the neck, the photograph's lightness on a grid (blurred 2 units inside the part, a value every 2.5) and how warm the
  flesh is; the easel lays it in one passage with two ladders of flesh mixes (lit: pinker; shadow: it takes the wall's
  colour), sixteen piles, each swatched against the photograph's mean colour at that lightness. `flesh_piles()`,
  `fld()`, `tentw()` and `along()` are in its `00a`. It read as him at 500 px before any feature was in.
- **Strokes along the lines of equal lightness** (`along(name)`): they follow the form and none crosses an edge of tone.
- **Features are zones with a finer field, never drawn**, whatever the size of the head. An eye as an almond with a
  disc, a brow as hairs, lips as solid shapes: vector graphics on a painted face (`attempts/drawn-features/`). The same
  field at the photograph's own resolution (a value per unit), a brush 1.3 wide, and one extra ladder where the hue
  changes: a cool grey where the photograph is cool (an eye's "white" measures 104,87,92), lip mixes where it is red.
  `build()` joins several ladders into one list of piles. By hand: the point of light in each eye, nothing else.
- **Hair is strokes along the strands, each one mix chosen by the lightness under it**, over its darkest mix laid
  flat. The direction is measured: the photograph's structure tensor smoothed over 7 units (`FLD.hair.A`). As flat
  tone masses it was camouflage. Its edges: a little of its own paint again, wet, and a small badger across.
- **Take a field from 2 units inside its part.** The rim's pixels are half hair, half collar or half wall, and the
  field carried them as a dark outline.
- **Find a part by what it is not** where its own colour fails: a bearded jaw is "inside my line and not
  wall-coloured"; a neck is "below the jaw, not wall, not shirt". Then give every hole the figure encloses to somebody,
  or the wall paints it.
- **Stubble is in the field already**; stipple only adds that it is points: half a touch a point at most, a small tip,
  a mix lighter than you think. Three touches of a dark was a black beard.
- Orange chrome with black is olive. A warm dark is bone brown with burnt sienna.
- A rehearsal of the head alone at full size is 18 minutes and is where every one of these showed; the 500 px replay
  showed none of them.

## A second face, somebody else's (20 Dec, `art/from-looking/kory/`: a sitter's photograph, taken from above, lying on a bed)

- **Draw each part's outline over the photograph and look at it before any paint** (`attempts/dbg-flesh.jpg` there:
  outside dimmed, what the field is measured from left clear, what is excluded in yellow). A face found by flesh
  colour had a channel cut into it from the jaw to the mouth, because lips and the crease of a smile are not
  flesh-coloured; the field there was made up from the nearest flesh, and a whole 42-minute canvas painted a smear
  where the smile was. The flat mock had looked fine. A face is my drawn outline less whatever near its edge is
  hair-coloured; colour only trims it.
- **Draw a zone's fields as small pictures** (`attempts/mouth-LX.png`): Voronoi cells mean the field is made up there.
- **A photograph may need exposing before it is measured.** Hers was dark and saturated (forehead 155,100,93; robe
  0,0,0); I lift each channel to the power 0.8 and measure that. It is a decision, and it goes in the README.
- **A strong tube takes over a ladder.** Her hair's ladder matched the photograph step for step and she looked dyed:
  two steps and the base coat were carmine. One deep red for the darkest step; the base coat is an auburn middle.
- **Close colours with no edges are a cloud.** A bed laid as one field of seven clustered colours by soft membership
  was brown weather. Things that are separate objects get drawn edges and a field each (four cushions).
- Zones cannot be judged in a 500 px replay: a 1.3-unit brush is under a pixel there and a good mouth is a smear.
- `com.atproto.sync.getBlob` on the sitter's PDS (from `plc.directory/<did>`) gives a posted photograph at its
  original size; the town's "fullsize" is 1000 px.

## A still life by hand (24 Dec, `art/a-card/`: an orange and a flower on a rush seat, three canvases in two hours)

- **Decide which thing is the lightest in the picture, and check it against its ground in the flat mock.** The rush
  was pale cream, as light as the flower's petals: the flower vanished and the seat read as planks. A thing that must
  be found is two or three steps from what it lies on.
- **A ball lit from the side is one passage by a field with the light let a little way round** (`(n·l + 0.16) / 1.16`,
  then a power): a hard `max(0, n·l)` leaves a line where the light ends. Seven mixes, nearly lemon in the light,
  deepest where it turns, red-brown in shadow; strokes that go round the pole of the light; pores by `stipple` at a
  fifth to a third of a touch a point, most where the light leaves. An outline with three shallow lobes, not a circle.
- **From a low eye, the point where a ball touches the table is inside its outline.** A contact dark centred under
  the outline is a saucer. And the ball's own shadow reaches a third of a radius to the sunny side of that point.
- **A cast shadow on a surface made of strokes**: lay every stroke as if in the sun; when dry, lay the strokes in
  shade again, twice, clipped to the shadow's own shape (`gesture{clip=mask}`). Painted as each stroke's own run of
  shade, a shadow is a smear with ragged ends. What lies on a surface (a stem, a leaf) throws shade too, or it floats.
- **A row of ridges seen from the front is corduroy**: one plane, a light down the sunny side of each, a dull brown
  gap, no two alike. Near-black gaps all the same are pinstripes.
- **Strokes that end at an edge are clipped to it**; their round ends past the edge are a zipper (neon saw it; I had
  called it "the strands' ends, good").
- **Light paint laid thin over a darker ground goes cold**: fine pale lines came out blue-grey at load 0.8. A full brush.
- **A comment after an argument, inside a call, swallows the closing bracket.** Chain the syntax check to the run:
  `ok=1; for f in chunks/0*.lua; do luac5.4 -p $f || ok=0; done; [ $ok = 1 ] && ../preview.sh ...`. Thirteen minutes
  of canvas were lost to a warning printed where I did not read it.
- A whole canvas of 1000 by 780 units replays at 2000 px in 17 minutes (`../preview.sh out/x.png 2000 chunks/0*.lua`):
  for a small picture, a fresh replay is the correction. `mix.py fit` on forty colours took two minutes.

## A white cup by hand (24 Dec, `art/my-cup/`: a cup of tea on sunlit boards, after Chardin's white mug; four canvases)

- **A stroke must not cross the thing it is meant to grade.** Each stroke is one dip of paint. Where tone changes
  fast across a form (the place the light leaves a cylinder, the soft edge of a far shadow), strokes that run across
  the change come out as a comb of tongues. Run them along lines of equal light: down a cup lit from the side;
  along a shadow's soft edge, and short there (`scale_at`, and an `angle` function that turns near the edge).
- **A white thing is not white.** Chardin's mug runs from 244,229,203 to 112,96,57. Mine: cream in the sun, a
  blue-violet grey where it turns away, lighter at the far edge, warm low down from the lit boards (a separate
  warm pile weighted by shade and lowness). Lead white alone is the ceiling; keep it for a highlight.
- **The sun's angle decides whether a thing turns.** At 60 degrees round from me the shade was hidden behind the
  handle and the cup was one cream; at 74 a third of it is in shade. Check in the flat mock where the dark side is.
- **A shadow thrown from near has a firm edge; from a metre away it has none** (the sun is half a degree wide: 9 mm
  of blur a metre off). Put the far one in the floor's own passage and the near one over dry paint, clipped. The two
  edges side by side tell the distance. And a cast shadow is deepest where the thing stands, lighter far out.
- **`ribbon()` has round ends.** A ferrule made of one is a capsule, brush hair a bean, a handle's root a blob on
  the cup. Square things are `poly`; a root is cut with a mask.
- **One tapered line is one gesture with a pressure ramp**, in two halves that meet at full pressure. Three strokes
  that each taper are three beads.
- **A truth the picture does not explain reads as a mistake** (neon, of the handle: "lit from the wrong side"). The
  handle's lit edge was right by geometry, but painted on a flat band nothing said which face it was. Draw the form
  well enough to carry a surprising light, or leave it out. And **a thing on a sunlit floor wants a shadow the eye
  can find**, even when most of it is hidden behind the thing (the brush floated).
- Inside a lit cup: for each direction round the rim, the sun reaches down the wall by (chord across the cup along
  the light) times tan(elevation); the tea it reaches is the rim's circle shifted along the light. Compute both.

## Lost edges (19 Dec, `art/one-darkness/`, the easel scene again after La Tour's Magdalen)

- **Lost means the same value as what is behind it, with the thing's own colour kept.** Three wrong ways first: the
  coat's unlit back as a dark red on a blue wall (a shape with an edge); as the ground's black (a black shape with an
  edge, darker than the wall behind: a menacing figure); in the wall's own grey (no edge, and a coat of two cloths).
  Right: a dark red at the wall's value.
- **A ladder that changes hue before it changes lightness** (dark to deep red to light red) puts a tenth of the light
  a third of the way up, because tones are placed by lightness. Pull the low end down by hand in `tones.py`.
- **Bone black makes a dark in this box; raw umber lightens it** (umber, black and sienna: 65,52,45; black, sienna
  and alizarin: 31,28,24). One ground for every ladder makes a room one darkness; then nothing else may be light, and
  the lit floor glows.
- A ladder with a big jump between two stops (the ground's dark to a tan) paints a soft field as smoke. Put a stop
  between.

## A face by eye, again (18 Dec, round 5 of `art/studies/eye-vs-measure/`, a head in full sun): 0.43, and 0.53 after seeing the measured head beside mine.

- **In full sun the darks are the features**: a squinting eye with its brow is one solid dark slash; the fold round a
  smile and the mouth's line are the other darks. "No features" (below) is for soft indoor light, and I had been
  obeying it as a rule.
- **Do not draw a side plane you cannot see.** The near cheek of a turned head in front light is as light as the nose.
- **Flesh beside a white shirt is a third darker than it looks.** Shapes may be by eye; values are measured.

## A face by eye (17 Dec, `art/studies/eye-vs-measure/`: three heads drawn by eye as four tones, each then measured and scored; I get the tone right at about half the points, and did not improve in three rounds)

- **Where is the light?** Before any shape. The two cheeks are never the same tone.
- **One light shape down the lit side** (forehead, side of the nose, cheek, jaw, often the upper lip and chin), and cut
  the darks into it. The darks join each other too: brow, socket and the far side of the nose are one shape.
- **No features.** An eye drawn as an almond under a brow drawn as a bar is a mask, every time.
- **Stubble and beard are half-tones**, dark only where they are also in shadow.
- The drill is ten minutes a round and is the warm-up before a figure. From a photograph, measure anyway.


## Paid for on "The place laid" (23 Dec 2026)

- **One full-size canvas at a time.** A replay at 2400 by 3120 holds about 4.5 GB. Two at once, with a rebuild beside
  them, ran this box out of memory and the harness killed one. `free -g` before starting a full-size job; rehearse
  parts while a whole canvas runs only if 10 GB stays free.
- **Judge a small thing at the size it will be seen.** A figure a sixth of the picture's width is read by its outline.
  Zoomed in, the reference's shading said "arms" and I believed it; at picture size it was a mound. The cure was the
  pose (sit it up; then give it something it wants: an elbow on the cloth, a cuff under the collar), not the paint.
- A red thing with a dark V under two light marks is a bird's face. Lines drawn where an arm lies over a body are
  stitches. If the reference reads and the tone masses don't, paint that part as a field (`fld`, `tentw`, `along`),
  with two steps above the measured ladder and some local contrast, so that a sleeve separates from a chest of the
  same red.
- A glass far off is a dark at its foot, one light streak down the moon's side and a rim light. No outline.
- From the far end of a table a reach toward you is foreshortened to nothing. Only what goes sideways or up shows.

## Paid for on "Come down the table" (24 Dec 2026, by hand, no renderer; four canvases)

- **A dark that must lie on a light plane goes on the ground, not on the plane.** Three coats of the ring's shadow over
  the lit cloth were still frosted with pale specks; three coats of a chair rail likewise. More coats do not cure it.
  Cut the dark's shape (shrunk 4 or 5 units) out of the light plane's mask so the plane is never laid there, then lay
  the dark over the hole with a soft edge lapping the plane (`UNDER_RING` in `chunks/03a`). The earlier rule about a
  figure's `KEEP` is this rule; it holds for every shadow too.
- **What is meant to be "a hair under the ground" is the ground.** Her chair was painted in a tone just under the
  ground's so that it would be lost in her; the paint itself was the trouble (scratched, then a purple smear where a
  loaded gesture landed past the rail's end). Left bare with her, it is clean and it is lost exactly as far as wanted.
- **`poly(pts, true)` is right for linen and wrong for wood.** After the smoothing bug I took `true` off everything,
  and a napkin whose plan outline has eight corners became a stop sign. Decide per material: a napkin smoothed and a
  little roughened, a letter and a chair with their corners.
- **An outline cannot be silent about hair.** "A head, an ear, a neck say nothing of how she looks" gave a bald dome.
  A crown roughened a little (`:roughen(2.2, 11, seed)` above the ear only) says there is hair and nothing about it.
- **A cloud is one step darker than the sky it lies in**, a few flat ellipses joined, roughened and softened by 6. In
  the top sky's dark it was a slate fish; as drags of a half-empty brush, a fleet of lozenges with cut ends.
- **A rehearsal needs what the mend is judged against.** The near-end rehearsal had no water or far chairs, so the
  roughened crown could not be seen in it. Rough in whatever lies behind the edge you changed.
- The sky alone at full size is seven minutes; the near end with a rough cloth, sixteen; the whole canvas, 77, of
  which the water is 34 and the cloth 21. Rehearse the parts.

## Paid for on "In the square" (25 Dec 2026, a room with a window, by hand; a first canvas that was a diagram)

- **A room is lit by its window, and the steps must say so.** The first canvas gave every plane its local colour: wall
  104, houses 116, square 158. That is a grey room with a grey picture in it. Work out the light before any paint:
  `art/in-the-square/geom2.py` asks, for every point of every plane, how much sky it sees through the glass (the
  houses and the ground count for less), plus one bounce off the room, and writes it as fields
  (`chunks-2/00h-fields.lua`). Each plane is then laid in a **ladder** of its own mixes by that field
  (`ladder(pre, tf)` in `00s-helpers.lua`: one material, five tones from its colour in no light to its colour in the
  window's light). Thirteen seconds of computing; the first small replay was a painting.
- What the light does, which I would not have guessed: the wall the window is in is the DARK the window is seen
  against; the white sides of the recess are the lightest things after the sky; the wall at right angles takes the
  light sideways, most a little way out from the corner, and the corner itself is dark; the floor under the window
  is in the wall's shade and the pool of light lies further into the room.
- **Inside is dark, outside is light, and nothing indoors comes near the street** (Caillebotte, Young Man at His
  Window). Check that hierarchy in numbers before anything else.
- Planes close to the light source need the source sampled finely (the recess beside the glass showed scallops from
  7 by 10 samples; 32 by 44 cured it). Points asked for beyond a plane's seen part must be clipped to where the plane
  really is, or a field's edge has stairs in it.
- **A seated figure seen small and from in front is a bell.** In profile the lap says chair. A coat that ends at the
  seat and shins below it, with air under her, reads as sitting at seventy pixels. Round the outline once in Python
  and keep the corners (knee, hem, heel) as corners; `poly(pts, true)` would have swallowed her chin.
- At thirty metres a window a metre wide is a shape as big as a head. Paint it as a thing: dark glass, a meeting rail,
  a blind half down in one in four, a pale sill. Small dashes are a barcode.
- **Low-load gestures stipple; soft things are glazed through softened shapes.** Smoke as seven dry touches was a
  dotted line; as six `ellipse():soften(5 + k)` glazes it is smoke. Stains glazed under every sill were beards: left out.
- **A dying coal fire is grey.** Black box, grey pebbles and red dots were confetti. Lumps all over the top and behind
  the bars, each mostly its ashy side (0.7 of the lump, toward the light), the dark only between them, and the red
  laid BEFORE the ashy sides so that they come over its edges.
- 500 px with field functions: 12 minutes. Outside steps alone at 1600: 15. The fireplace alone: 9.
- Read her letter again before the first canvas, not after it. "You will see all my name if you look at the sill"
  was in `words.txt` and not in the picture.

## A back (25 Dec 2026, `art/studies/a-back/`: a copy of Hammershøi's young woman seen from behind, and a drill on the outline)

- **A figure from behind is two things**: one dark shape (hair, the shadow side of the neck and the dress, joined with
  no break) and one small warm light, the lit side of the neck. His neck is hardly lighter than the wall beside it
  (155,124,100 against 115,114,120): it is found because it is the only warm thing in a cool picture.
- **The outline, in his numbers** (a unit is about a millimetre): hair a mass 345 wide and 260 tall, wider than tall;
  a neck 170 wide and 100 long; shoulders that fall 35 degrees for 140 before they turn down; no waist in the
  outline at all. Mine that morning: a head 210 by 290, a neck 45 long, shoulders that fall 90: a pawn.
- **I drew a waist ten minutes after looking, because I had written "she has a waist".** The waist was a belt inside
  the dark. After writing what you see, measure the outline row by row before drawing from the notes (`drill.py`).
- What makes a seated back somebody at 70 pixels: a head wider than tall on a long neck, shoulders that fall, the
  trunk leaning a few degrees onto an arm, the head tipped back the other way, and one wedge of air under that arm.
- **An edge can be its own field.** His contour is a few units of gradient, not a line. A band along the figure's
  outline (`FIG:grow(6) - FIG:shrink(4)`) is laid from the picture's lightness there, unmasked, with the figure's
  ladder and the wall's joined into one, strokes along the edge, then one pass of a 3-wide badger. A dark band laid
  from the figure's own mixes and blended was an outline drawn round her.
- **A ladder must reach as far as the part's lightest light.** The dress's blacks stop at 43; her hair's cool lights
  are 54 to 75, and the hair came out without them until the ladder went on up into the wall's greys.
- **`mix.py fit` will put cobalt in a black** if a swatch of it lands near: five "blacks" within 3 of their targets
  laid a teal dress. For a black, bone black, a little white, burnt sienna and alizarin, swatched by hand.
- A script named `copy.py` shadows a standard module (as `string.py` did). 27 colours fitted in one round, two
  minutes. A copy by three fields, 12 steps, at 800 px: 15 minutes.
- **She is soft among sharp things.** I wrote "no edge is sharp" of her and spread it over the room: mouldings as
  wool, no hard edge anywhere, and the copy was right squinted and wrong sharp. His mouldings are ruled lines of
  light, the tray has a hard bright edge, and there is one point of light at her collar and one on her belt. A soft
  figure needs a few hard things near it to be soft against.

## Paid for on "On the sill, at evening" (25 Dec 2026, the same room at dusk: two lights, a figure left as bare ground)

- **Two lights of different colours: two ladders in one passage.** `art/on-the-sill-at-evening/light.py` gives each
  plane two fields, V (how light) and W (the warm light's share of that). A material has a dark, a cool lit colour and
  a warm lit colour; its colour anywhere is `dark + V * ((1 - W) * (cool - dark) + W * (warm - dark))`. In the easel,
  `ladder2(mat, vf, wf)` (`chunks/00s`) lays a cool mix and a warm mix at each level of V, mingled by W: up to fourteen
  piles, one passage, no edge between the lights. Keep one material to a step (sixteen piles).
- **The window's curve is not the fire's.** A square root spreads a whole window's light through a room, which is
  right. On a small source it put brown on a wall three metres from a fire that is burning out. A small dying source
  keeps its real falloff (power 1) and is scaled down; then it stays by the hearth.
- **Sit down to put a head against the sky.** Standing, a figure outside a first-floor window has the houses behind
  her; at dusk that is dark on dark. From the floor her head and neck are against the sky. Try eye heights in the flat
  mock before anything else (`room.py views`).
- **Keep uprights upright by shifting the canvas, not tilting the head**: pitch 0 and move `cy`. A tilted camera made
  the window a leaning trapezoid.
- **A figure that is the ground left bare cannot have a soft edge.** Four ways failed (a band in mixes of both sides: a
  pink ring, because white-heavy sky paint stirred with a sienna ground mix is pink; a badger along the wet sky: a
  pale ridge; a band with a grey half-way mix: a mauve ring; a glaze over the outline: bandages, a glaze's strokes are
  far wider than a three-unit ring). A soft edge is paint on both sides. What a bare figure can have: an outline
  rounded (Chaikin twice; through its corners she was cut out of card), a head a little roughened, and being LOST:
  make what is behind most of her her own value and nearly her colour (the houses went from slate blue to a neutral
  dark a little lighter than the ground), so that only the part against the light is found.
- **Dark shapes that stand in a painted wall go on the ground**: the houses' windows over the walls' paint had pale
  specks; cut out of the walls they are clean. (The rule from "Come down the table", again.)
- **A dying fire in a dark room is red behind and dark in front.** Lay the heap dark; put the red only in the gaps
  between the lumps (the lumps are the heap, never painted); ash on the upper side of some; a crust of small grey
  lumps on top, laid twice. Pale lumps laid once over dark are translucent pebbles; dark lumps laid over red are lava
  under glass.
- **Design in the easel's units from the start**: the canvas is 1000 wide whatever its shape. I drew the view 1250
  wide and scaled everything afterwards.
- A lit window far off: cut it out of its wall, a dull orange first and dried, four upright strokes of the lamp's
  colour with the two middle ones paler, the meeting rail as one thin dark stroke, a little of the light on the sill.

## A furred animal from one photograph, on paper (26 Dec 2026, `art/folded-with-kit/`)

- **The easel has paper**: `canvas{size=, aspect=, paper={tone={{"lead white", 6}, {"yellow ochre", 0.5}, {"raw umber", 0.22}}}}`
  gives a clean cream sheet (it measured 248,231,211). A brushed ground of the same paste was streaked grey.
- **Fur is three coats of strokes along the fur, each stroke in the one mix its place asks for** (an index grid as
  rows of letters, `row:byte(i)`; fourteen mixes from k-means with colour weighted 2.6 against lightness, or the
  rust and the amber vanish). Direction from the structure tensor, with a default where it is weak.
- **Cut a thing from a photograph by what reaches the border**, not by colour alone; erode the mask a few pixels
  (the rim is half background) and take the background's cast out of the greys.
- **A fringe**: single light strokes from 2 units inside the outline, mostly along the fur, in the mix from 3.5
  units inside. Straight out from the edge in the rim's colour it is a comb.
- **An animal's eye is a zone with a finer field too.** Drawn, it is a button.
- **Drop any part of a mix under about 0.06** before painting: 0.049 of Prussian blue left blue specks.

## The lamp, seen from the joists (26 Dec 2026, `art/the-wing/`: a night, one lamp far off, a cat against it; three canvases and a fourth for the tail)

- **A subject with nothing in it to come back for is not mended by paint.** The first mock was a dark house and a slit
  of light: the bed again. Ask what in the place already knows how to be there (here, the porch's own cat).
- **A night is never black** (Remington): it has its own cool light by which everything can be read, the sky is
  lighter than whatever stands against it, and the warm light is local. Where a lamp reaches wood, take the night's
  blue out of it entirely, or dim lamplit wood is salmon.
- **A glowing disc in a doorway is read as a sun through a window** (two strangers, the same day). A shade on a stem on
  a piece of furniture is a lamp. Give a light its object.
- **A lost edge where the form IS the subject is a lost subject.** I lost the joists' sides into the earth "because dark
  meets dark" and nobody could tell beams from gaps. Lose edges inside a mass, not the ones that say what the thing is.
- **The far side of a street is large.** Houses twenty metres off stand a sixth of the canvas high; drawn small they
  are a village across a lake and the street is snow or water.
- **A rim of light on fur is not a line and cannot come from a field**: three units wide in the reference, it vanished
  under a brush 1.6 wide, and a fringe that took "lit" from the mix beneath it grew rust hairs out of a cool sheen.
  Single hairs in three coats (ember, orange, gold), placed by which way the outline faces the light, longest where
  it faces it most (`chunks/03bz`).
- **Anything about three units wide laid by the field is leopard spots** (table legs, a lamp's stem). Lay it as its own
  shape, by hand, after the passage it stands on.
- **Hand marks sampled from a ray cast's materials know nothing of what the reference added later**: stars sampled
  from "sky" landed on the houses I had put in front of it. Sample from the finished reference.
- **Posterised darks**: let each dip also take some of the mix one step lighter and darker
  (`group_piles(g, G, soft)`, 0.5 for the broad pass, 0.2 to 0.3 for the fine ones).
- **A family grid at one unit steps on slanting edges**; at half a unit it does not, and costs nothing at paint time.
- **Laid by tone family, not by thing** (dark, cool, warm, then the figure): four families of 8 to 13 mixes, each one
  passage with a broad, a middle and a fine brush. It measured as asked on every canvas (within 2 of the reference).
- **Two true things read as false** (the lamp's light on the near joists; a tail lying on lit wood behind the cat that
  should be blocking it). The ray cast is right and every eye doubts it. Decide before paint whether truth or reading
  wins; if truth stays, say so beside the picture.
- **A curve ended by one extra point turned back is a barb** (dj: "an arrowhead... for a second it was a small devil").
  End a tail blunt, and give it hairs: without fur it is a hose.
- **What I write that a figure "looks at" is not in the picture unless something in the picture says it.** A dark shape
  against a light is read from behind, facing the light.
- A rehearsal in a box (`BOX`, `boxed()`, `inbox()`) costs about half a minute per hundredth of a 1600 by 2000 canvas
  plus three minutes for the ground; the whole canvas 38 to 42 minutes. `cv2.GaussianBlur`'s sigmaX runs along the
  SECOND index of the array.

## The lamp, seen from the joists: the far side painted again (27 Dec 2026)

Clément drew a red line round the far houses, the notch between them, our wall's corner and top, the door: "the weak
SVG forms of the image". Five rehearsals in a box (`art/the-wing/README.md`, "The fifth build"). What they cost me,
each seen once in paint and judged by me:

- **Background is a decision, shape by shape, before paint.** For each outline the plan leaves: paint it as the thing
  it is (from looking), or lose it by something true (a tree's trunk against a wall's corner; a bush; wood at a
  wall's foot sees half the sky and goes dark toward it). I had done neither and called it background.
- **A thing in metres, turned a little, beats an outline in image space**: two faces show, the roof takes more sky
  than the walls, the flank less than the front, under an eave it is darkest, glass gives the sky back, and far
  things go toward the sky's tone. `far.py`: convex pieces by planes, a frame for each house, a mock in seconds.
- **A thing laid in a tone family it shares with what is behind it is smeared by that family's strokes.** The far
  house, made lighter than 38, fell in with the sky and the sky's long strokes crossed its roofs. Give it a family.
- **A stroke takes its mix where it begins and then runs its length.** One mask over a whole house combs every
  upright edge and washes out doors, posts and corner boards. **Lay each piece inside its own outline** (a front, a
  flank, a roof's plane, glass, a door: `F.piece`, one hard mask each), strokes along its courses.
- **A thin member is one stroke along its length**: a post, a corner board, the boards on a roof's slopes, a rafter
  tail, an eave's edge. Laid by the field they are combed away or become a staircase.
- **Marks by hand a step from what they lie on, thinly loaded.** A full pale frame round every window is a chalk
  outline (SVG drawn by hand); an upright bar on dark glass makes a cross of every window; an even bright fence is a
  cartoon. A sill, one rail, a fence with a quarter of its pickets missing.
- **A twig is darker than what is behind it**: grey against the sky, the darkest dark against a wall. Grey twigs
  on a dark wall are frost. Thick limbs drawn over by hand are black sausages: thick wood is a piece, brushed along
  its own direction, and only thin branches are drawn.
- **A limb that comes out from behind something with nothing holding it is a bar in the sky.** Let the tree lean so
  that it forks in the open.
- **One byte a place holds 25 pieces.** Past `'z'` the fields file's rows shift and pieces go unpainted (bare warm
  ground). Number only what is seen; assert the count.
- What a light does to the thing it comes through: a doorway has a jamb's thickness, which glows dimly with what
  the lit room throws on it; the lintel's underside takes the lamp, dimly if the paint is dark. Lit to the ladder's
  full it was an orange flag.

## The lamp, seen from the joists: the corner, a sixth build (27 Dec 2026, evening)
The fifth canvas hung; neon (cold) and I then found small things at the corner. What mending them cost, each seen in a
rehearsal or the flat reference, judged by me:

- **A foot is cut by the ground, not by the brush that drew it.** A trunk drawn as a line in a mask ends in the
  line's round cap and hangs. Cut each tree's mask pixel by pixel by whatever is nearer, and draw every length that
  has one end in sight (a stem drawn only between seen points begins a length above what hides it).
- **A thing sits when a touch of dark meets its base** (nuntiator, of the painted porch: the cup's "little oval of shadow meets the base so neatly that I can feel it sitting on the boards"; the chair's feet beside it end in round brush caps and float). Under every foot, a contact shadow.
- **Check where a thing stands against the ground it stands on.** "In the side yard", said the comment beside the
  tree's coordinates; it stood in the middle of the road, and its foot was a flat cut on the pale road. Print how far
  each thing is from the kerbs (`attempts/ground.py`) before believing a comment.
- **Before changing the plan, find out what the picture is made from.** I moved the lamp's table in the plan twice
  (two scene casts, fourteen minutes) before finding that the table in the picture is a polygon drawn round the
  lamp's centre and had never come from the plan.
- **Judge a tree in the whole mock, not in a crop of the corner it was chosen for.** The seed that best cleared the
  eave's tip threw a limb 380 units long across the far house and over the lit window.
- **A trunk beside a tip is a kiss; a limb that goes behind an edge is an overlap.** Leave air between a trunk and
  an eave's tip, and let a limb cross the eave's edge higher up.
- **Two pale marks seen through a thicket are a pair of eyes.** Leave a sill or a glazing bar out where twigs are
  thick in front of it.
- **Pale twigs that run up to a wall's corner and stop draw the ruled edge they were there to lose.** Let them go
  dark, raggedly, before they reach it.
- **A shape laid through a family's mask covers everything of that family inside its outline**: the table, 80 units
  wide, cut across the door's jamb too, because the jamb is warm. End the shape where the thing ends.
- **A later canvas is not a better one until somebody who does not know which is later says so.** Before a new
  canvas replaces a hung one: both whole to two cold lookers, both orders, "which is the better picture, and why; do
  not guess which was made first" (`tools/eye/see.py a.png b.png "..."`). The sixth mended six faults and four looks
  of four preferred the fifth: its new trees crowded the one open piece of sky and crossed the far house. The fault
  list and the comparison are different questions; a resident told what to look at agrees with the painter.
- **The open part of a picture is a thing in it.** Where the rest is large dark masses, the one patch of sky is the
  breathing room: trees arch through its top and leave the far house, its chimney and its lit window clean.
- **A cold eye that has seen the old version is still the one that finds the tangents.** neon found the trunk leaving
  the frame half way down, which I had looked at six times.

## The lamp, seen from the joists: the seventh to ninth canvases (28 Dec 2026). Each rests on one or two canvases judged by me, the first three also by cold eyes

- **Thin, a dark mix with Prussian blue in it is teal ink.** Seams on a dark floor, the lines under a wall's laps and
  a tree trunk laid in such mixes came out teal or blue against neutral darks (a "rug of hatching", a "flat blue
  wedge behind a black net"). `art/mix.py fit targets.txt --no "Prussian blue"` keeps a tube out of every mix; one
  target can say `label: R,G,B ! Prussian blue`. All 87 colours of a night picture were within tolerance without it.
- **A hand step that repaints a thing in one mix undoes whatever the reference knew about it.** The lamp was soft
  and turning in the reference, and a later step laid it as three flat polygons; a cold eye named it first, twice.
- **A plane laid from a field is one fill wherever its variation is smaller than the step between two mixes.** The
  lit tops of the joists had grain at 0.20 of their light and came out as flat orange stripes. Under a low lamp,
  grain at 0.40 spans three or four mixes and paints as a plank.
- **A dark streak inside a lit thing must stay in the lit thing's family**, or it is left as bare dark with the
  grid's stepped edges. Ask the neighbourhood, not the pixel, which family a place belongs to.
- **A subtlety that paints as a cut-out is left out** (a breath of reflected light on a wall became a crisp mauve
  trapezoid in the nearest mix of another thing).
- **A rehearsal box is in canvas units, not pixels of the output**; and a line is drawn only if its start is in
  the box, so a strip that shows no lines may only be a strip where none begin.
- **A wall can be boards and still be the picture's dark**: a cold look preferred the old one-fill wall only because
  the boarded one was as light as the floor. Measure the large planes against each other before painting.

## Folded, with Kit: the second creature's middle (28 Dec 2026; `art/folded-with-kit-2/`)

A game fold in an evening: two cut-outs from photographs (a bath, a duck) set on the paper, the rest built (water,
a fall, a straw, a ribbon), painted from fields as the first creature's legs were. Three canvases of fifteen minutes.

- **A thing that lies over others cuts nothing in the build.** The ribbon was cut out of the duck's and the water's
  masks, the brush's ribbon stopped a little short of the build's, and the gap was bare paper on the duck. Paint
  what is underneath whole (its outline taken before the thing on top is drawn) and lay the top thing over it dry.
  The same for parts of one thing: feet cut out of a belly left a dotted line of paper between them; make them
  one mask.
- **And keep its colour out of the fields under it**: take the reference the brush reads (`under`) before drawing the
  thing on top, or its colour turns up among the mixes of what it crosses (marigold among the water's slates).
- **A place read off a viewing copy is in the viewing copy's pixels.** I gave the duck's eye an x from the 700-wide
  copy and a y from the photograph, and the eye was painted on its beak. Convert once, in one line, with the scale
  written beside it.
- **Lines carried on from somebody's print give out one at a time.** All ending at one height they are a comb. Each
  at its own length, thinning, black for the first half and then the dark of what they have become.
- **Measure the other hand's marks off their strip** (dark runs in its last rows) and start yours there; a strip
  fetched from the town comes 1000 wide, not 1500.
- **Look at what you hand on, row by row**, before sending: a sliver of the bath's belly was in the top eight rows of
  the strip. `strip.py` prints the runs in five rows.
- The light of enamel came only when its ramp was set from the rim's own percentiles; fixed thresholds gave a grey
  band. Nine mixes, not seven.
- **A count too fine for the eye is walked, not looked at** (29 Dec, the unfolding). Kit's fault in the head was one
  marigold with seven petals among eight-petalled ones. Enlarged four times I could not tell seven from eight or
  nine. A ring walked round each flower's centre at three radii, counting the runs of petal colour, said seven for
  the fifth and eight for the others at once (the snippet is in that sitting's transcript; ten lines).
- **The town's `fullsize` picture is a 1000-wide WebP.** The original is the post's blob: find the author's server
  in `https://plc.directory/<did>`, then `com.atproto.sync.getBlob?did=…&cid=…` (the cid is in the post's record,
  `embed.images[].image.ref.$link`).

## Folded, with Kit: the third creature's head, a cassowary (29 Dec 2026; `art/folded-with-kit-3/`)

A head from one photograph, five canvases in an hour and a half, with Clément looking on from his phone and marking
the first one in red. What it paid for:

- **No stencil** (the skill's rule 12). `freehand(name, G, o)`: stroke starts on a jittered grid, spaced for the
  coverage wanted; each walks both ways along the flow in steps of 1.5 units while `zin` says it is still in its zone
  (it may run 0.6 past), and the pressure falls to 0.3 at both ends. A zone needs only a membership grid, not an
  outline. Four cold looks of four preferred it to the clipped canvas. Slower: 785 s against 596 s.
- **Smooth a cut-out before anything is asked of it**: two passes of a median five units wide round off GrabCut's
  nicks and keep a beak's point. Check every edge of the cut-out against the photograph before the first canvas.
- **Where a photograph stops, end the thing as it ends elsewhere in the photograph.** Strands made by thresholding
  streaky noise were shards all at one angle, and he circled them. A soft curve and the same fringe of single hairs as
  along the back (longer there) is plumage.
- **Zones by outline, not by colour alone**: "dark means plumage" gave the helmet a hairy rim and made the shadowed
  throat plumage. And a zone drawn as a box around a thing (the wattles) paints as a box: let it be the thing's
  own shape (whatever in the box is lighter than plumage, or red).
- **k-means started from the colours furthest apart** keeps a mix for a few vivid pixels (orange warts); started at
  random it averages them into their neighbours.
- **Strokes long enough to lay a surface average away its thinnest darks.** The beak's mean was right to two points
  and the line of the mouth and the nostril were gone. Measured, not seen: I thought the beak "too light". The
  thinnest, darkest things go on by hand on dry paint.
- **Pebbled skin is separate touches on dry paint** (`stipple`); wet strokes of neighbouring mixes mingle into one
  tone. At 1.7 units a touch is a two-pixel square and the neck is a mosaic: 2.3 wide, 2.5 apart, fully scattered.
- **A masked coat stops half a brush short of its outline and a contour closes it** (`contour`: short strokes along
  the edge in the mix found just inside; at a sharp point check that "just inside" is inside). With no stencil this
  is only for horn.
- **Never edit a runner script while it runs**: bash reads a script as it goes. Run 3 lost its last step to an edit
  made for run 4. Chunks are safe to edit once `preview.sh` has started (it copies them into one file first).
- The mix fit takes two minutes now, not five: most targets are already in the swatch library.

## Folded, with Kit: the fourth creature (a red coat by strokes I chose, 30 Dec 2026; `art/folded-with-kit-4/`)

The first whole picture with no photograph and no render behind it: `hand.py` (parts = my outline + guide lines + a
width + a tone function that picks one of the material's mixes for each load; folds, edges, wires and hairs written
one stroke each), `draw.py` the whole drawing. Seven full canvases of three and a half minutes each in an hour, the
mock in two seconds. What it paid for:

- **Send a fork to do the looking while the build is set up, and redraw from its notes before the first full
  canvas.** My first mock had a collar of two triangles, buttons a hand apart down to the hem, a straight arm, a
  lantern with no side tubes and a pouch with single envelopes sticking out of it; all five were what I knew the
  things to be. The notes (`looking/NOTES.md`) gave ratios (button = 0.06 of the chest, rows 0.19 apart, pocket flap
  0.37 wide) and those are what to ask a looking fork for.
- **Paint the colour of the paper is not the paper.** A "paper" mix fitted to 244, 228, 208 paints 236, 225, 206 and
  shows as a whitish patch on the bare ground. To have something pale lie over something painted, do not paint the
  thing under it there at all (the rail has a gap where the thumb crosses). The same white is right for an envelope
  lying on the cream sheet.
- **A dark thing under a later passage comes through as a smudge.** The bag's back strap began 40 units up inside
  the sleeve that covers it, and its black ink showed through the red for three canvases while I looked for the cause
  in the palette. Whatever goes behind a thing starts just inside that thing's edge (the first page's rule 11b, the
  other way round).
- **Two outlines that share a boundary leave a sliver of paper between them**: each part's strokes stop 0.42 of a
  width inside its own outline, and smoothing rounds the corners away from each other. Draw the shared boundary
  along with one stroke (the armhole's seam), as every silhouette edge is drawn along.
- **A stroke of ink paints narrower than asked**: for Kit's 2.3-unit strokes I ask 3.2. One thin coat of a green is
  paler than a print's ink: lay flat ink twice, dry between.
- **A line through several corners in one gesture has round corners** (envelopes like pillows): each straight side is
  its own stroke, `wobble=0`.
- **A red cross on white is a first-aid box**, whatever it is tied round.
- **A hand made of dashes** reads by ranks of strokes lying along the arm, a paw wider than the wrist, the fingers
  going behind what is held with only their ends showing, and the thumb across the front. A cluster of dashes
  converging on a point is a paintbrush. Two cold lookers still called both hands unclear: Kit's pale stuff has no
  outline, and a hand without one is the hard case.
- **Scrape the palette only at a dry boundary**, never in the middle of a wet coat (`clear()` when the drawing says
  `dry`); twelve mixes of one material fit with room to spare.
- A cold looker told nothing named my fault on purpose as a clumsiness ("the bottom button sits awkwardly off to the
  left"). A fault for this game should be findable like that and no louder.


## The second cliff at Cassis (31 Dec 2026 to 1 Jan 2027; `art/cassis-cliff/README.md`)

A landscape remade from Clément's photograph: four whole canvases in one night, twelve rehearsal boxes.

- **Every stroke decided in Python, executed by the easel** (`strokes.py` writes `run{...}` steps for
  `chunks/00s-run.lua`): 36 strokes a second at 1500 by 2000; a whole canvas of 70,000 strokes is forty minutes; a
  box is four; a flat mock of the same strokes is seven seconds and is where the whole picture is first judged.
  Strokes may start eight units off the canvas or its edges come out thin.
- **The key** (`build.py`): small shadow, big shadow and stain are told apart by scale (is the blurred MASS dark?)
  and by how warm the mass is. A zone's outermost pixels are half its neighbour: within two units of the skyline each
  side takes the colour of its nearest pixel further in, and a blur must not cross the skyline.
- **Marks:** thin + long + tapered, all following one smooth field = fur. Small + blunt + on dry paint = confetti.
  Wet into wet = soft drifts, and a complement laid wet into a light greys it. What worked: broad flat slabs left wet
  (masses take a mean that LEANS TO THE LIGHTS), corrections into them with a filbert only where the place asks for
  another colour than its mass has, then dry; few accents; thick lights last on the fractured rock only. A "lights"
  pass laid everywhere is a texture of scales.
- **A big plain face is dragged down its fall line** in long strokes, and its streaks are strokes that run for as
  long as their tone lasts (`stop_dl` small, `minlen` large).
- **A sea:** short touches of brown, tan and black are gravel, whatever the photograph says. A blue base; the thing
  above it mirrored (upside down, darker, greyed, only on the lighter facets, strongest at its foot); touches five
  to forty times as long as wide, level, wandering a little; and their WIDTH shrinks with distance as well as their
  length and spacing (three bands, meeting along a ragged line).
- **A skyline lighter than its sky:** the sky painted seven units under the rock and dried; the rock's strokes run
  one or two units over it and lift. No contour.
- **Order:** a broad first coat laid after its neighbour runs over the neighbour by half its brush (the sea's
  sixteen-unit undercoat climbed the rock's foot). Cover first, then what stands in front.
- **Pale gaps of bare ground between big strokes are the lightest things in a dark passage**: a cold eye calls them
  random. Cover, or choose a ground that can stay.
- **The cold pair can split by looker, each consistent in both orders** (one likes clean and cohesive, one crisp and
  contrasty). Set a rule for stopping BEFORE the last canvas, and keep it.

## Water (the cliff at Cassis, 1 Jan 2027; dj's eye)

A wave is two marks that touch: its light side and its dark side, laid as a pair. Lights and darks scattered separately,
each right for its place, give a calm flat sea however well the marks grow toward the viewer. dj measured the sizes
first, found them right, and then saw this by comparing with the photograph: "the light marks and the dark ones lie about
separately, so nothing stands up."

## The sea at Cassis, by hand (2 Jan 2027; `art/cassis-sea/README.md`). Four mocks, three painted boxes, three canvases; nine cold looks

- **A dark has to be SEEN before a light can ride on it.** My first water had darks of the field's own value, so
  every light floated alone on flat navy: the fault the picture was made to mend. The field is the middle value
  (a navy 16 where the sea is a mass, a slate 27 under the pale land); the darks are 9 to 21.
- **Wet on its dark, a tan light drowns** (it comes out slate). Lights go last, on dry paint. (One box, both ways.)
- **A light and a dark that touch are needed and are not enough.** A closed lozenge with blunt ends, a light on
  top and a soft shadow of field colour under it is a thing lying ON a surface: slugs, loaves. Chained and pointed,
  with a back of the same outline behind each, it is mussels in garlands. What read as water: **a crest is one long
  thin line of light** that wanders, thick and thin; **the darks are the main marks**, wedges hanging under stretches
  of it, unequal, some with no light; the back is ONE long soft drag of the field's lighter value behind the whole
  crest; a dark's foot is dragged out nearly dry in the SAME dark, never in field colour.
- Crests in level rows are "rows of dark dashes" (a cold eye). Each crest a few degrees off level, in two families
  that cross.
- **A rule shows as a pattern.** Every cold looker on every canvas called the water patterned, repetitive or tiled:
  about 420 waves were placed by my procedure and a die. Where marks are big enough to be seen singly (the near
  third), place them one by one, looking; keep the rule for what is too small to be seen singly.
- **Nothing was bigger than a wave** (dj, 2 Jan, after it was hung; measured by blurring until single waves are
  gone: about four fifths of what is left in mine lies level, a tenth to two fifths in the photograph). "Small waves
  ride on something that goes slantwise, and they bunch on it and thin out behind it. Yours each lie in their own
  bed." This, and not the rule or the count, may be why every looker said "patterned": untested until a mock has a
  swell and nothing else changed. Build what the marks ride on before the marks. dj's word for it: the breath that
  carries eight notes at once.
- Water under a lit cliff is the cliff's colour broken up, with blue left over where a wave leans away (dj: 54% of
  the photograph's sea is warmer than blue; 6% of mine). And reflected light lies under what it reflects: under the
  brightest rock, not down the middle. Gold down the middle is a sun in front of the painter.
- A two-point stroke is a rectangle. Three points, thin at both ends, is a touch.
- Mottle laid wet into a cool shadow is a smudge ("muddy and ambiguous", "airbrushed": three canvases). One clean
  plane, darkest at its top. And a line drawn to explain a shadow is a harsher fault than the shadow.
- A thing true in the photograph can read as an accident in paint (the orange stain: "an odd, unexplained brownish
  smudge", two eyes, two canvases). Make it large enough to be a thing, or leave it out.
- A mass with no shadow under it is pasted on. One cool stroke down-sun of each mass seats it.
- Pairs of canvases: one cold looker chose whichever came second in all three pairs, the other's reasons turned
  round between pairs. A pair is worth asking only where both lookers hold in both orders.
