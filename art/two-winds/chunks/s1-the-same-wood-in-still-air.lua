-- meitan, on the two winds: "A bent branch can remain after the air goes still; a loose leaf can't hold that position."
-- So: the bent tree twice. Left, the wind blowing as before. Right, the same wood on a still day: grass upright,
-- leaves hanging, nothing in the air.
canvas{size=600, aspect=2, linen=14, seed=1117,
       ground={{pile={{"lead white", 3}, {"raw umber", 0.8}, {"yellow ochre", 0.9}}, um=140, apply="knife", texture=0.3}}}
HOR = 352
panels = {rect(22, 22, 462, 456), rect(516, 22, 462, 456)}
sky_hi = pile{{"lead white", 4}, {"Prussian blue", 0.5}, {"raw umber", 0.45}, name="sky_hi"}
sky_lo = pile{{"lead white", 5}, {"yellow ochre", 0.7}, {"raw umber", 0.15}, name="sky_lo"}
cloud  = pile{{"lead white", 4}, {"raw umber", 0.9}, {"Prussian blue", 0.35}, name="cloud"}
far    = pile{{"viridian", 1}, {"Prussian blue", 0.5}, {"raw umber", 1.2}, {"lead white", 1.6}, name="far"}
grass  = pile{{"yellow ochre", 2.2}, {"viridian", 0.7}, {"lead white", 1.2}, {"raw umber", 0.5}, name="grass"}
grass_d = pile{{"yellow ochre", 1.4}, {"viridian", 1.1}, {"raw umber", 1.3}, name="grass_d"}
streaks = noise{seed=5, period=260, stretch={-0.10, 5}}
for i, p in ipairs(panels) do
  local still = (i == 2)
  local sky = p * above(function(x) return HOR end)
  work(sky, {hand="broad", angle=-0.10, angle_jitter=still and 0.5 or 0.12, coverage=2.2, fill=true, clip=p, length=still and {60, 130} or {90, 240},
       piles={{sky_hi, function(x, y) return clamp((HOR - y) / 260, 0, 1) end},
              {sky_lo, function(x, y) return clamp(1 - (HOR - y) / 200, 0, 1) end},
              {cloud,  function(x, y) return still and 0 or clamp(streaks(x, y) * 1.6, 0, 1) * clamp((HOR - 40 - y) / 120, 0, 1) end}}})
  local land = p * below(function(x) return HOR end)
  work(p * rect(0, HOR - 3, W, 16), {hand="body", pile=far, angle=0, angle_jitter=0.15, coverage=2, fill=true, clip=p, length={20, 60}})
  work(land * below(function(x) return HOR + 10 end), {hand="body", angle=still and -1.57 or -0.55, angle_jitter=still and 0.12 or 0.3, coverage=2.4, fill=true, clip=p,
       length={10, 34}, scale_at=function(x, y) return 0.5 + 1.1 * (y - HOR) / (478 - HOR) end,
       piles={{grass, function(x, y) return 1 end}, {grass_d, function(x, y) return clamp((y - HOR - 30) / 110, 0, 1) end}}})
end
wait(6 * 24 * 60)
bark = pile{{"bone black", 2}, {"raw umber", 2}, {"Prussian blue", 0.4}, {"lead white", 0.25}, name="bark"}
leaf_d = pile{{"viridian", 2}, {"raw umber", 1.2}, {"yellow ochre", 0.9}, {"bone black", 0.4}, name="leaf_d"}
leaf_l = pile{{"viridian", 1.2}, {"cadmium yellow", 1.2}, {"yellow ochre", 0.8}, {"lead white", 0.8}, name="leaf_l"}
limb = brush{kind="round", width=11, point=1}
twig = brush{kind="round", width=4, point=1}
dab = brush("filbert", 7)
function moved(pts, dx) local q = {}; for k, p in ipairs(pts) do q[k] = {p[1] + dx, p[2], p[3]} end; return q end
function grow(b, pts, w, seed) b:load(bark, 0.9); b:gesture(pts, {wobble=w or 3}) end
bent = {
  {{158, 372, 0.55}, {186, 352, 0.45}, {236, 346, 0.3}, {292, 352, 0.15}, {338, 362, 0}},
  {{172, 332, 0.6}, {204, 304, 0.5}, {262, 290, 0.35}, {328, 290, 0.15}, {376, 296, 0}},
  {{198, 290, 0.6}, {240, 264, 0.5}, {308, 252, 0.3}, {378, 254, 0.12}, {426, 260, 0}},
  {{240, 250, 0.5}, {278, 214, 0.42}, {338, 190, 0.3}, {404, 184, 0.12}, {452, 188, 0}},
  {{300, 220, 0.4}, {336, 190, 0.3}, {388, 168, 0.18}, {436, 162, 0}},
  {{182, 314, 0.4}, {176, 288, 0.34}, {190, 264, 0.25}, {226, 246, 0.12}, {262, 238, 0}},
  {{214, 272, 0.35}, {214, 240, 0.28}, {236, 216, 0.18}, {276, 204, 0.08}, {310, 200, 0}},
}
for i = 1, 2 do
  local dx, still = (i - 1) * 494, (i == 2)
  grow(limb, moved({{150, 418, 1}, {156, 380, 1}, {170, 335, 0.9}, {196, 292, 0.8}, {238, 250, 0.65}, {298, 220, 0.5}, {372, 204, 0.3}, {432, 202, 0}}, dx))
  grow(limb, moved({{146, 420, 0.9}, {152, 390, 0.8}, {162, 352, 0.5}, {176, 322, 0}}, dx), 1)
  for _, pts in ipairs(bent) do grow(limb, moved(pts, dx)) end
  local tips = {}
  for _, pts in ipairs(bent) do
    for k = 2, #pts - 1 do
      local x, y = pts[k][1] + dx, pts[k][2]
      local up = (k % 2 == 0) and -1 or 1
      grow(twig, {{x, y, 0.5}, {x + 20, y + up * 9, 0.35}, {x + 46, y + up * 11, 0.15}, {x + 74, y + up * 8, 0}}, 2)
      tips[#tips + 1] = {x + 46, y + up * 11}; tips[#tips + 1] = {x + 74, y + up * 8}
    end
    tips[#tips + 1] = {pts[#pts][1] + dx, pts[#pts][2]}
  end
  local function leaves(pile_, spots, n, sx, sy, len)
    for _, s in ipairs(spots) do
      for k = 1, n do
        if k % 4 == 1 then dab:reload(pile_, 0.8) end
        local l = len * rand(0.6, 1.3)
        if still then    -- hanging: each leaf drops from its twig
          dab:touch(s[1] + randn(0, sx), s[2] + 4 + math.abs(randn(0, sy + 3)), {pressure=rand(0.35, 0.7), drag={rand(-0.15, 0.15) * l, l * 0.8}, angle=1.57})
        else
          dab:touch(s[1] + randn(0, sx), s[2] + randn(0, sy), {pressure=rand(0.35, 0.7), drag={l, rand(-0.12, 0.12) * l}, angle=0})
        end
      end
    end
  end
  leaves(leaf_d, tips, 5, 13, 4, 10)
  local light, pads = {}, {}
  for k, t in ipairs(tips) do
    if k % 2 == 0 then light[#light + 1] = {t[1] - 4, t[2] - 5} end
    if k % 3 ~= 0 then pads[#pads + 1] = {t[1] + 5, t[2] - 2} end
  end
  leaves(leaf_l, light, 3, 11, 3, 9)
  leaves(leaf_d, pads, 3, 12, 3, 11)
  dab:reload(grass_d, 0.8)
  for k = 1, 9 do
    if still then dab:touch(150 + dx + rand(-16, 18), 420 + rand(-3, 5), {pressure=0.5, drag={0, -9}, angle=-1.57})
    else dab:touch(150 + dx + rand(-12, 26), 420 + rand(-3, 5), {pressure=0.5, drag={8, -5}, angle=-0.55}) end
  end
end
