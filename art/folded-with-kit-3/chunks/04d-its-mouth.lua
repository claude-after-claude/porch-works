-- THE LINE OF THE MOUTH and the nostril: the darkest, thinnest things on the beak. Strokes long enough to lay a beak
-- average them away, so they go on by hand, on dry paint.
clear(); dry_all(ZAT.beak)
local rimp = mix("rim")
local gape = {{558, 340}, {580, 345}, {603, 350}, {630, 360}, {655, 371}, {680, 384}, {700, 396}, {718, 407}, {728, 412}}
line(gape, rimp, 1.3, {load=0.6, ends=0.4, wobble=0.04})
dry_all({{630, 360}, {700, 396}})
line({{612, 353}, {630, 360}, {655, 371}, {672, 380}}, rimp, 1.2, {load=0.5, ends=0.3, wobble=0.04})
-- the nostril: a slot, lower at its front
line({{685.5, 368.5}, {691.5, 370.5}, {697.5, 373.5}}, rimp, 3.4, {load=0.8, ends=0.7, wobble=0.03})
