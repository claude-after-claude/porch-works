-- The window. Its frame faces me and is in shade, but it is the lightest shade in the room; the panes are each their
-- own grey, the upper ones lighter (sky), the lower darker (the house across the street), and no two alike; the
-- reveal on the right and the sill are in the sun.
local days = 0
while (drying(300, 300) ~= "dry" or drying(400, 500) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={U_BLK, U_MID, U_MID2, U_LIGHT, C_DARK}}
FRAME_W = pile{{"lead white", 9}, {"raw umber", 0.5}, {"bone black", 0.25}}                      -- about 190,182,175
FRAME_S = pile{{"lead white", 7}, {"bone black", 0.7}, {"raw umber", 0.4}}                       -- 135,133,136
SUN     = pile{{"lead white", 10}, {"raw umber", 0.25}, {"yellow ochre", 0.12}}                  -- 225,209,193
PANE_L  = pile{{"lead white", 6}, {"raw umber", 1.0}, {"bone black", 0.3}}                       -- 158,143,141
PANE_M  = pile{{"lead white", 3.5}, {"raw umber", 1.4}, {"bone black", 0.7}}                     -- 119,108,107
PANE_D  = pile{{"lead white", 2.2}, {"raw umber", 1.2}, {"bone black", 1.0}, {"cobalt blue", 0.1}}
LINE_D  = pile{{"bone black", 2}, {"raw umber", 1.5}, {"lead white", 0.8}}
-- the frame as one light mass, lighter toward the right where the sun is nearer
local fm = rect(244, 141, 287, 471)
work(fm, {hand="body", tool="filbert 10", pile=FRAME_W, piles={{FRAME_S, function(x, y) return clamp(1.1 - (x - 244) / 200, 0.15, 1) * 0.7 end}, {FRAME_W, function(x, y) return 0.3 + clamp((x - 244) / 250, 0, 1) end}},
          coverage=2.4, clip=true, angle=math.pi / 2, length={30, 80}, mix_jitter=0.05, fill=true})
-- the panes: two casements, each two panes wide and three high, above and below the transom
local rnd = noise{seed=77, period=3, octaves=1}
local pb = brush{kind="filbert", width=13, lay=1.3}
local hb = brush{kind="rigger", width=1.4, point=0.8}
local n = 0
for _, cas in ipairs{{275, 394}, {406, 519}} do
  for _, half in ipairs{{169, 369, PANE_L, PANE_M}, {394, 588, PANE_M, PANE_D}} do
    local pw, ph = (cas[2] - cas[1] - 7) / 2, (half[2] - half[1] - 14) / 3
    for c = 0, 1 do for r = 0, 2 do
      n = n + 1
      local x0, y0 = cas[1] + c * (pw + 7), half[1] + r * (ph + 7)
      local v = rnd:at01(n * 3.7, n * 1.3)
      local pm = rect(x0, y0, pw, ph)
      -- each pane: mostly one of its two greys, some of the other, laid in a few upright strokes
      work(pm, {hand="body", tool={kind="filbert", width=11}, pile=half[3], piles={{half[3], 0.15 + v * 1.3}, {half[4], 1.3 - v * 1.3}}, coverage=2.6, clip=true, angle=math.pi / 2, angle_jitter=0.1, length={30, 60}, mix_jitter=0, fill=true, seed=n})
      -- and hatched over, the way he hatches them: a few thin dark lines, level or upright, not the same from pane to pane
      hb:reload(LINE_D, 0.5)
      for k = 1, 1 + math.floor(v * 3) do
        local t = (k + rnd:at01(n, k)) / 7
        if (n + k) % 2 == 0 then hb:stroke({{x0 + 3, y0 + ph * t}, {x0 + pw - 3, y0 + ph * t + 1}}, {pressure=0.12})
        else hb:stroke({{x0 + pw * t, y0 + 3}, {x0 + pw * t + 1, y0 + ph - 3}}, {pressure=0.12}) end
      end
    end end
  end
end
-- the sunlit reveal on the right, in slanting bars, and the sill
local sb = brush{kind="flat", width=7, lay=1.8}
for i = 0, 9 do
  local y = 160 + i * 44
  sb:reload(SUN, 0.9); sb:stroke({{522, y}, {530, y + 26}}, {pressure=0.6, ramps={0.1, 0.1}, clip=rect(519, 141, 13, 471)})
end
local sl = brush{kind="flat", width=10, lay=1.8}
sl:reload(SUN, 0.95); sl:stroke({{262, 603}, {400, 604}}, {pressure=0.75, ramps={0.02, 0.02}})
sl:reload(SUN, 0.95); sl:stroke({{400, 604}, {535, 605}}, {pressure=0.8, ramps={0.02, 0.02}})
-- where frame meets wall on the left, and the frame's own shadow lines: thin, not ruled
local ln = brush{kind="rigger", width=1.8, point=0.8}
ln:reload(LINE_D, 0.6); ln:gesture({{245, 141, 0.3}, {244, 300, 0.4}, {245, 460, 0.3}, {244, 610, 0.35}}, {wobble=1.5})
ln:reload(LINE_D, 0.5); ln:gesture({{268, 160, 0.2}, {267, 380, 0.28}, {268, 595, 0.2}}, {wobble=1})
ln:reload(LINE_D, 0.5); ln:gesture({{399, 160, 0.25}, {400, 380, 0.3}, {399, 595, 0.22}}, {wobble=1})
ln:reload(LINE_D, 0.5); ln:gesture({{268, 381, 0.2}, {400, 382, 0.3}, {522, 381, 0.2}}, {wobble=1})
