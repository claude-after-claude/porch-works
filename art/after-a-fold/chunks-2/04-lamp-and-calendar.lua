-- SOMETHING LEFT RUNNING: a lamp nobody put out, lit in daylight and doing nothing. A small warm light inside the
-- cool one, against the dark of the wall. AND THE THING THAT IS WRONG: a tear-off calendar on the wall that says 26.
palette{scrape={PAPER, EDGE, NOTEP, ENV, LETP, SLIP, LINEP, ENV_D, TABLE_F}}
local n = 0
while (drying(880, 450) ~= "dry" or drying(60, 300) ~= "dry" or drying(860, 620) ~= "dry") and n < 300 do wait(2 * 24 * 60); n = n + 2 end
LM, LD = 0.315, 0.635
BASE = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.3}, {"lead white", 1}, name="lamp foot"}                     -- 66,58,56
BASE_L = pile{{"lead white", 3}, {"raw umber", 1.5}, {"bone black", 0.6}, {"yellow ochre", 0.4}, name="lamp foot, its top"}
GLOW = pile{{"lead white", 6}, {"Naples yellow", 1.2}, {"yellow ochre", 0.6}, name="the shade, lit"}                             -- 240,202,121
GLOW_D = pile{{"lead white", 3}, {"yellow ochre", 1.6}, {"burnt sienna", 0.5}, {"raw umber", 0.3}, name="the shade, its rim"}
CORE = pile{{"lead white", 8}, {"Naples yellow", 1.0}, name="inside the shade"}                                                  -- 238,214,141
function ell(m, d, h, r) local s = S(d, h); local el = math.atan(EYE - h, d); return X(m, d, h), Y(d, h), r * s, r * s * math.sin(el) end
-- the foot and its small shadow toward me
local fx, fy, frx, fry = ell(LM, LD, 0.006, 0.05)
work(ellipse(fx + 3, fy + 9, frx, fry), {hand="body", tool="filbert 6", pile=SH_TABLE, coverage=2.2, clip=true, angle=0, fill=true})
blend(ellipse(fx + 3, fy + 11, frx + 6, fry + 5) - ellipse(fx, fy, frx, fry), {angle=0})
work(ellipse(fx, fy, frx, fry), {hand="body", tool="filbert 6", pile=BASE, coverage=2.8, clip=true, angle=0, fill=true})
work(ellipse(fx - 4, fy - 3, frx * 0.6, fry * 0.45), {hand="body", tool="filbert 4", pile=BASE_L, coverage=1.6, clip=true, angle=0, fill=true})
blend(ellipse(fx, fy, frx - 3, fry - 2), {angle=0})
local stem = brush{kind="round", width=6, point=0.2, lay=2}
stem:reload(BASE, 0.9); stem:stroke({P3(LM, LD, 0.008), P3(LM, LD, 0.07), P3(LM, LD, 0.135)}, {pressure=0.6})
-- the shade: a cone seen a little from above, so I look into its top, where the bulb is
local bx, by, brx, bry = ell(LM, LD, 0.115, 0.062)
local tx, ty, trx, try = ell(LM, LD, 0.205, 0.036)
local pts = {}
for a = 0, 16 do local t = math.pi * a / 16; pts[#pts + 1] = {bx - brx * math.cos(t), by + bry * math.sin(t)} end      -- the lower rim, front
pts[#pts + 1] = {tx + trx, ty}; pts[#pts + 1] = {tx - trx, ty}
shadem = poly(pts) + ellipse(tx, ty, trx, try)
for pass = 1, 2 do
  work(shadem, {hand="body", tool={kind="filbert", width=10, lay=2.2}, pile=GLOW,
                piles={{GLOW, 1}, {GLOW_D, function(x, y) return 0.9 * clamp(math.abs(x - bx) / brx, 0, 1) ^ 2.2 end}, {CORE, function(x, y) return 0.8 * clamp(1 - math.abs(x - bx) / (0.5 * brx), 0, 1) end}},
                coverage=2.8, clip=true, angle=math.pi / 2, length={40, 110}, mix_jitter=0.02, fill=true})
  blend(shadem, {angle=math.pi / 2})
  if pass == 1 then local k = 0; while drying(bx, (by + ty) / 2) ~= "dry" and k < 300 do wait(2 * 24 * 60); k = k + 2 end end
end
local k = 0; while drying(bx, (by + ty) / 2) ~= "dry" and k < 300 do wait(2 * 24 * 60); k = k + 2 end
work(ellipse(tx, ty, trx - 2, try - 1), {hand="body", tool={kind="filbert", width=5, lay=2.4}, pile=CORE, coverage=2.8, clip=true, angle=0, fill=true})
blend((shadem:grow(2.5) - shadem:shrink(2.5)) - ellipse(tx, ty, trx + 4, try + 4), {angle=math.pi / 2})
local rim = brush{kind="round", width=3, point=0.5, lay=2}
local rp = {}; for a = 1, 15 do local t = math.pi * a / 16; rp[#rp + 1] = {bx - brx * math.cos(t), by + bry * math.sin(t) - 1.5} end
for i = 1, #rp - 3, 3 do rim:reload(GLOW_D, 0.6); rim:stroke({rp[i], rp[i + 1], rp[i + 2], rp[i + 3]}, {pressure=0.4}) end
-- THE CALENDAR, on the wall to the left of the window: a block of leaves, a dull red band, and the day it thinks it is
CM0, CM1, CH0, CH1 = -0.455, -0.345, 0.235, 0.395
function CAL(u, v) return P3(CM0 + u * (CM1 - CM0), WALL_D0, CH0 + v * (CH1 - CH0)) end
CALP = pile{{"lead white", 7}, {"bone black", 0.4}, {"raw umber", 0.5}, {"yellow ochre", 0.15}, name="calendar leaf"}            -- 157,148,147
CALR = pile{{"burnt sienna", 1.6}, {"raw umber", 1}, {"lead white", 1.2}, {"vermilion", 0.25}, name="calendar band"}
NUMP = pile{{"bone black", 2.5}, {"raw umber", 1}, {"lead white", 0.4}, medium=0.15, name="the 26"}
calm = poly{CAL(0, 0), CAL(1, 0), CAL(1, 1), CAL(0, 1)}
work(poly{CAL(0.04, -0.05), CAL(1.05, -0.05), CAL(1.05, 0.96), CAL(0.04, 0.96)} - calm, {hand="body", tool="filbert 5", pile=WALL_DK2 or BASE, coverage=1.2, clip=true, angle=0, fill=true})
work(calm, {hand="body", tool={kind="filbert", width=9, lay=2.2}, pile=CALP, coverage=2.8, clip=true, angle=math.pi / 2, fill=true})
work(poly{CAL(0, 0.8), CAL(1, 0.8), CAL(1, 1), CAL(0, 1)}, {hand="body", tool="filbert 6", pile=CALR, coverage=2.6, clip=true, angle=0, fill=true})
local k2 = 0; while drying(CAL(0.5, 0.4)[1], CAL(0.5, 0.4)[2]) ~= "dry" and k2 < 300 do wait(2 * 24 * 60); k2 = k2 + 2 end
GLY = {
  ["2"] = {{{0.12, 0.74}, {0.3, 0.95}, {0.64, 0.96}, {0.84, 0.76}, {0.78, 0.54}, {0.1, 0.03}}, {{0.1, 0.03}, {0.92, 0.03}}},
  ["6"] = {{{0.8, 0.9}, {0.5, 0.98}, {0.25, 0.8}, {0.12, 0.45}, {0.2, 0.15}, {0.5, 0.02}, {0.8, 0.15}, {0.85, 0.4}, {0.6, 0.58}, {0.3, 0.5}, {0.14, 0.35}}},
  ["7"] = {{{0.1, 0.95}, {0.9, 0.95}}, {{0.9, 0.95}, {0.4, 0.02}}},
  ["N"] = {{{0.1, 0.02}, {0.1, 0.95}}, {{0.1, 0.95}, {0.85, 0.02}}, {{0.85, 0.02}, {0.85, 0.95}}},
  ["o"] = {{{0.5, 0.6}, {0.2, 0.5}, {0.15, 0.2}, {0.4, 0.02}, {0.7, 0.15}, {0.75, 0.45}, {0.5, 0.6}}},
  ["v"] = {{{0.1, 0.6}, {0.45, 0.02}, {0.8, 0.6}}},
}
function write(at, text, u0, v0, cw, ch, br, p, load, press)
  local i = 0
  for ch1 in text:gmatch(".") do
    for _, st in ipairs(GLY[ch1] or {}) do
      local t = {}; for j, g in ipairs(st) do t[j] = at(u0 + (i + g[1] * 0.78) * cw, v0 + g[2] * ch) end
      br:reload(p, load or 0.5); br:stroke(t, {pressure=press or 0.4})
    end
    i = i + 1
  end
end
local nb = brush{kind="round", width=5.5, point=0.4, lay=2}
write(function(u, v) return CAL(u, v) end, "26", 0.14, 0.14, 0.37, 0.52, nb, NUMP, 0.8, 0.55)
