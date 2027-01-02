-- What makes the face: round dark eyes on the horizon, two long antennae, small hooked mandibles; and a firm dark
-- line wherever one form lies over another, and nowhere else.
EYE = pile{{"bone black", 2}, {"raw umber", 0.5}, {"Prussian blue", 0.1}, name="eye"}
LINE = pile{{"burnt sienna", 2}, {"bone black", 0.9}, {"vermilion", 0.3}, name="line"}
RIM = pile{{"lead white", 4}, {"chrome yellow", 0.4}, {"vermilion", 0.12}, {"Naples yellow", 1}, name="rim of light"}
EYESKY = pile{{"bone black", 2}, {"lead white", 1}, {"Naples yellow", 0.3}, name="sky in an eye"}
GLINT = pile{{"lead white", 10}, {"Naples yellow", 0.3}, name="glint"}
rb = brush{kind="round", width=7, point=1, lay=1.6}
fine = brush{kind="round", width=4, point=1, lay=1.6}
function antenna(cx, s, p, b, off)
  local o = off or 0
  local pts = {{cx + s * 22 + o, 208, 0.95}, {cx + s * 27 + o, 176, 0.85}, {cx + s * 36 + o, 140, 0.75}, {cx + s * 50 + o, 104, 0.62}, {cx + s * 70 + o, 72, 0.5}, {cx + s * 96 + o, 46, 0.36}, {cx + s * 126 + o, 30, 0.2}, {cx + s * 150 + o, 26, 0.0}}
  if o == 0 then b:reload(p, 0.9); b:gesture({pts[1], pts[2], pts[3], pts[4]}, {ramps={0.0, 0.0}}) else b:reload(p, 0.9); b:gesture({pts[2], pts[3], pts[4]}, {ramps={0.2, 0.0}}) end
  b:reload(p, 0.8); b:gesture({pts[4], pts[5], pts[6]}, {ramps={0.0, 0.0}})
  b:reload(p, 0.7); b:gesture({pts[6], pts[7], pts[8]}, {ramps={0.0, 0.3}})
end
function mandible(cx, s, p)
  -- a small claw on the lower face: straight down beside the mouth, then hooked in to a point; the two do not meet
  rb:reload(p, 0.9)
  rb:gesture({{cx + s * 29, 396, 0.9}, {cx + s * 31, 412, 0.85}, {cx + s * 27, 427, 0.6}, {cx + s * 18, 434, 0.35}, {cx + s * 11, 430, 0.0}}, {ramps={0.0, 0.2}})
end
function lines(cx)
  fine:reload(LINE, 0.9); fine:gesture({{cx - 62, 424, 0.3}, {cx - 30, 441, 0.6}, {cx, 446, 0.7}, {cx + 30, 441, 0.6}, {cx + 62, 424, 0.3}}, {ramps={0.1, 0.1}})
  fine:reload(LINE, 0.9); fine:gesture({{cx - 112, 548, 0.2}, {cx - 56, 568, 0.55}, {cx, 574, 0.6}, {cx + 56, 568, 0.55}, {cx + 112, 548, 0.2}}, {ramps={0.1, 0.1}})
  fine:reload(LINE, 0.7); fine:gesture({{cx, 172, 0.5}, {cx, 205, 0.4}, {cx, 246, 0.0}}, {ramps={0.0, 0.3}})
end
for _, cx in ipairs{CXN, CXS} do
  for _, s in ipairs{-1, 1} do
    lay(ellipse(cx + s * 70, HZ, 23, 23), EYE, {w=5, angle=math.pi / 2, length={10, 30}, at={{cx + s * 70, HZ}}})
  end
  lines(cx)
  mandible(cx, -1, LINE); mandible(cx, 1, LINE)
end
antenna(CXN, -1, ORM, rb); antenna(CXN, 1, ORM, rb)
antenna(CXS, -1, ORD, rb); antenna(CXS, 1, ORD, rb)
dry_all{{CXN - 70, HZ}, {CXN + 70, HZ}, {CXS - 70, HZ}, {CXS + 70, HZ}, {CXS + 50, 104}, {CXN - 50, 104}}
-- north: the lit side of each antenna and the glints, upper left; south: the rim down the sun's side, the lit edge
-- of each antenna, the glints upper right
antenna(CXN, -1, ORL, fine, -1.5); antenna(CXN, 1, ORL, fine, -1.5)
antenna(CXS, -1, RIM, fine, 1.8); antenna(CXS, 1, RIM, fine, 1.8)
rimm = (HS - HS:shrink(6)) * rect(CXS + 34, 190, 90, 230) + (TS - TS:shrink(5)) * rect(CXS + 60, 470, 110, 62)
lay(rimm, RIM, {w=3, angle=math.pi / 2, length={10, 40}, at={{CXS + 95, 300}}})
-- THE EYES. An eye that round and dark is a mirror. The one in the sun has the sun in its eyes: a point of light.
-- The one in the shade has no sun in its eyes; it has what it is looking at, which is the other one, lit: a small
-- touch of the lit orange in the middle of each eye. Both have a dim cap of sky at the top.
for _, cx in ipairs{CXN, CXS} do for _, s in ipairs{-1, 1} do
  local ex = cx + s * 70
  lay(ellipse(ex, HZ, 19.5, 19.5) * rect(ex - 22, HZ - 22, 44, 10) , EYESKY, {w=3, length={8, 24}, passes=1})
end end
for _, s in ipairs{-1, 1} do
  fine:reload(GLINT, 0.8); fine:touch(CXN + s * 70 - 9, HZ - 9, {pressure=0.55})
  local ex = CXS + s * 70   -- a head and shoulders, as small as the brush will make them
  lay(ellipse(ex, HZ - 1, 3.1, 3.9) + poly{{ex - 5.6, HZ + 9.5}, {ex - 4.2, HZ + 4.6}, {ex + 4.2, HZ + 4.6}, {ex + 5.6, HZ + 9.5}}, ORL, {w=2, angle=math.pi / 2, length={3, 8}, at={{ex, HZ + 2}}})
end
