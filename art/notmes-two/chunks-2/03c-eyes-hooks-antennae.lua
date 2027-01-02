EYE = pile{{"bone black", 2}, {"raw umber", 0.5}, {"Prussian blue", 0.1}, name="eye"}
LINE = pile{{"burnt sienna", 2}, {"bone black", 0.9}, {"vermilion", 0.3}, name="line"}
HOOK = pile{{"lead white", 4}, {"yellow ochre", 2}, {"vermilion", 0.25}, {"Naples yellow", 1}, name="hooks, pale orange"}
DOT = pile{{"vermilion", 1.2}, {"burnt sienna", 1.5}, {"yellow ochre", 0.4}, name="the two dots"}
GLINT = pile{{"lead white", 10}, {"Naples yellow", 0.1}, name="glint"}
rb = brush{kind="round", width=7, point=1, lay=1.6}
fine = brush{kind="round", width=4, point=1, lay=1.6}
thick = brush{kind="round", width=11, point=0.7, lay=2.4}
function antenna(cx, s, p, b, off) local o = off or 0
  local pts = {{cx + s * 20 + o, 242, 0.95}, {cx + s * 25 + o, 208, 0.85}, {cx + s * 34 + o, 172, 0.75}, {cx + s * 48 + o, 136, 0.62}, {cx + s * 68 + o, 104, 0.5}, {cx + s * 94 + o, 78, 0.36}, {cx + s * 124 + o, 62, 0.2}, {cx + s * 148 + o, 58, 0.0}}
  if o == 0 then b:reload(p, 0.9); b:gesture({pts[1], pts[2], pts[3], pts[4]}, {ramps={0.0, 0.0}}) else b:reload(p, 0.9); b:gesture({pts[2], pts[3], pts[4]}, {ramps={0.2, 0.0}}) end
  b:reload(p, 0.8); b:gesture({pts[4], pts[5], pts[6]}, {ramps={0.0, 0.0}})
  b:reload(p, 0.7); b:gesture({pts[6], pts[7], pts[8]}, {ramps={0.0, 0.3}})
end
HK = {-41, -25, -9, 9, 25, 41}
function hooks(cx, p, ox, oy)
  for _, d in ipairs(HK) do
    local top = 452 - 0.004 * d * d
    thick:reload(p, 0.95)
    thick:gesture({{cx + d + ox, top + oy, 0.8}, {cx + d * 1.06 + ox, top + 16 + oy, 0.95}, {cx + d * 0.92 + ox, top + 31 + oy, 0.7}, {cx + d * 0.6 + ox, top + 42 + oy, 0.0}}, {ramps={0.0, 0.25}})
  end
end
for i, cx in ipairs(CXS) do
  lay(EYES[i], EYE, {w=6, angle=math.pi / 2, length={10, 30}, at={{cx - 94, 332}, {cx + 94, 332}}})
  lay(ellipse(cx - 13, 386, 4.4, 4.4) + ellipse(cx + 13, 386, 4.4, 4.4), DOT, {w=2.5, length={4, 9}, passes=1})
  fine:reload(LINE, 0.9); fine:gesture({{cx + 2, 500, 0.5}, {cx + 1, 560, 0.6}, {cx, 626, 0.4}}, {ramps={0.1, 0.1}})   -- where the two shoulders meet
  hooks(cx, LINE, 2.2, 2.6)                                                        -- the dark each hook throws, down and right
  antenna(cx, -1, ORM, rb); antenna(cx, 1, ORM, rb)
end
HKD = {{CXL - 41, 470}, {CXL + 9, 470}, {CXL + 41, 480}, {CXR - 41, 470}, {CXR + 9, 470}, {CXR + 41, 480}, {CXL - 94, 332}, {CXR + 94, 332}, {CXL + 48, 136}, {CXR - 48, 136}}
dry_all(HKD)
for i, cx in ipairs(CXS) do hooks(cx, HOOK, 0, 0) end
dry_all(HKD)
for i, cx in ipairs(CXS) do
  hooks(cx, HOOK, 0, 0)
  antenna(cx, -1, ORL, fine, -1.5); antenna(cx, 1, ORL, fine, -1.5)
  for _, s in ipairs{-1, 1} do
    lay(ellipse(cx + s * 94 - 9, 321, 4.6, 4.2), GLINT, {w=2.5, length={4, 9}, at={{cx + s * 94 - 9, 321}}})
  end
end
