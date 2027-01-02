-- ITS FACE, BY HAND, on dry paint. The converter leaves the eye and the nose as smudges at this size (they are four
-- units across), and they are what a cat looking up is: the nose's dark tip, the lid's line, the eye's blue with a
-- dark rim under it.
clear(); stipple("cat", {d=1.25, w=1.2, box={704, 376, 748, 400}})
clear(); dry_all({{737, 390}, {712, 386}})
local dk = mix("cat00")
dab(710.6, 384.6, dk, 3.0)                                                         -- the nose
line({{734.4, 389.6}, {737.8, 388.9}, {741.6, 390.1}}, dk, 1.3, {load=0.7, ends=0.8, wobble=0.03})      -- the lid
line({{735.2, 393.4}, {738.4, 394.0}, {741.0, 393.0}}, dk, 1.2, {load=0.6, ends=0.6, wobble=0.03})      -- under the eye
dry_all({{737, 390}})
local eb = mix("eye")
for pass = 1, 2 do dab(738.0, 391.5, eb, 2.6); dry_all({{738, 391}}) end
dab(738.3, 391.4, dk, 1.2)                                                         -- the pupil
