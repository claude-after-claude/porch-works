-- A HAND, FROM LOOKING. A copy of the writing hand in Holbein's Erasmus (1523, Louvre), to learn what a hand is
-- before I paint another one. Positions read by eye off a grid; colours measured. 28 Nov 2026.
canvas{size=400, aspect=1000/716, linen=14, seed=2811, ground={{pile={{"lead white", 10}, {"yellow ochre", 0.7}, {"raw umber", 0.35}}, um=100, apply="brush"}}}
function dry_all(pts) local n = 0; local wet = true
  while wet and n < 400 do wet = false; for _, p in ipairs(pts) do if drying(p[1], p[2]) ~= "dry" then wet = true end end; if wet then wait(2 * 24 * 60); n = n + 2 end end end
function lay(m, p, opt)
  opt = opt or {}
  for pass = 1, (opt.passes or 2) do
    work(m, {hand="body", tool={kind="filbert", width=opt.w or 10, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.8, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1,
             length=opt.length or {40, 120}, mix_jitter=0.02, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function clamp(v, a, b) if v < a then return a elseif v > b then return b else return v end end
-- how near a point is to a line of points: 1 on the line, falling off over r
function ridge(pts, r)
  return function(x, y)
    local best = 1e9
    for i = 1, #pts - 1 do
      local ax, ay, bx, by = pts[i][1], pts[i][2], pts[i + 1][1], pts[i + 1][2]
      local dx, dy = bx - ax, by - ay
      local t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy), 0, 1)
      local px, py = ax + t * dx - x, ay + t * dy - y
      local d = px * px + py * py
      if d < best then best = d end
    end
    return math.exp(-best / (r * r))
  end
end
-- the shapes, by eye
handm = poly({{112, 455}, {125, 428}, {160, 375}, {205, 305}, {250, 290}, {300, 255}, {370, 207}, {430, 202}, {500, 203}, {575, 197}, {625, 215}, {660, 250}, {700, 295}, {750, 335}, {795, 385}, {850, 445}, {900, 490}, {922, 530}, {927, 600}, {915, 730},
              {640, 730}, {615, 650}, {565, 580}, {525, 540}, {475, 520}, {400, 515}, {330, 520}, {285, 525}, {250, 505}, {237, 475}, {200, 462}, {175, 472}, {130, 480}}, true)
indexm = poly({{112, 455}, {125, 428}, {160, 375}, {205, 305}, {250, 290}, {300, 255}, {370, 207}, {430, 202}, {470, 205}, {440, 240}, {350, 318}, {250, 392}, {205, 445}, {175, 470}, {130, 480}}, true)
thumbm = poly({{237, 475}, {240, 445}, {255, 405}, {350, 382}, {500, 383}, {580, 378}, {620, 420}, {600, 500}, {525, 540}, {475, 520}, {400, 515}, {330, 520}, {285, 525}, {250, 505}}, true)
curlm = poly({{285, 522}, {275, 560}, {280, 610}, {300, 640}, {340, 645}, {365, 620}, {375, 570}, {372, 522}}, true)
hollowm = poly{{372, 528}, {400, 513}, {475, 518}, {525, 538}, {565, 578}, {615, 648}, {640, 730}, {360, 730}, {365, 620}, {375, 570}}
lowerm = poly({{290, 730}, {330, 668}, {420, 652}, {520, 657}, {600, 690}, {650, 730}}, true)
paperm = poly{{0, 185}, {92, 125}, {200, 300}, {330, 300}, {330, 730}, {0, 730}}
cuffm = poly{{800, 390}, {900, 365}, {1000, 385}, {1000, 730}, {880, 730}, {880, 430}}
allm = rect(0, 0, 1000, 716)
bgm = allm - paperm - handm - cuffm - hollowm - lowerm - curlm
-- THE RUB-IN: a transparent red-brown wherever it is dark
BROWN = pile{{"burnt sienna", 2.2}, {"raw umber", 2.2}, {"bone black", 0.6}, medium=0.55, name="the rub-in"}
local chk = {{300, 60}, {800, 200}, {950, 600}, {450, 600}, {600, 100}, {150, 80}}
work(bgm + cuffm + hollowm, {hand="glaze", pile=BROWN, coverage=1.0}); dry_all(chk)
work(bgm + hollowm, {hand="glaze", pile=BROWN, coverage=1.0}); dry_all(chk)
-- the ground behind: a red-black, a little greener and lighter in places, as the hanging is
BG = pile{{"bone black", 2.2}, {"burnt sienna", 1.6}, {"raw umber", 0.8}, name="behind"}
BG_G = pile{{"bone black", 1.4}, {"raw umber", 1.6}, {"green earth", 1.2}, {"burnt sienna", 0.5}, {"lead white", 0.15}, name="behind, greener"}
gn = noise{seed=5, octaves=3, period=160}
for pass = 1, 2 do
  work(bgm, {hand="body", tool={kind="filbert", width=14, lay=2.0}, pile=BG, piles={{BG, 1}, {BG_G, function(x, y) return 1.4 * clamp(gn(x, y) * 2 - 0.7, 0, 1) end}}, coverage=2.4, clip=true, angle=1.2, angle_jitter=0.6, length={30, 90}, mix_jitter=0.1, fill=(pass == 2)})
  dry_all(chk)
end
-- the cuff, and the hollow under the hand
CUFF = pile{{"bone black", 1}, {"raw umber", 1.5}, {"burnt sienna", 1.2}, {"lead white", 0.4}, name="cuff"}
HOLLOW = pile{{"burnt sienna", 2.4}, {"permanent alizarin", 0.5}, {"bone black", 0.7}, {"raw umber", 0.5}, name="hollow"}
HOLLOW_D = pile{{"bone black", 2}, {"burnt sienna", 1.4}, {"permanent alizarin", 0.4}, name="hollow, deepest"}
lay(cuffm - handm, CUFF, {w=12, angle=1.4, jitter=0.3, at={{950, 600}}, piles={{CUFF, 1}, {BG, function(x, y) return 1.5 * clamp((470 - y) / 60, 0, 1) end}}})
lay(hollowm - lowerm - curlm, HOLLOW, {w=10, angle=0.5, jitter=0.5, at={{450, 600}}, piles={{HOLLOW, 1}, {HOLLOW_D, function(x, y) return 1.6 * clamp((y - 600) / 70, 0, 1) end}}})
