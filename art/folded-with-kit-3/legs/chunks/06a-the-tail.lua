-- KIT'S SHAGGY BAND, taken at its word: strokes that point down and a little to the left, with paper between them. It
-- leaves the fold leaning left as Kit's does, then hangs, and ends in a tuft a hand above the cat's raised paw.
clear()
local ink = mix(STRAND or "ink")
local rnd = noise{seed=77, octaves=1, period=2}
local END = 326
local function cx(y) return 666 - 21.5 * (1 - math.exp(-y / 95)) end                                 -- its middle line
local function half(y) if y < 240 then return 20.5 - 5.5 * (y / 240) else return 15 * math.max(0, 1 - (y - 240) / 92) ^ 0.75 + 1.2 end end
local function strand(x, y, len, w, p, lean)
  local n = math.max(3, math.floor(len / 6)); local pts = {}
  local br = brush{kind="round", width=w}; local pr = br:pressure_for(w)
  local off = x - cx(y)
  for i = 0, n do
    local t = i / n; local yy = y + len * t
    pts[#pts + 1] = {cx(yy) + off * (1 - 0.3 * t) + lean * len * t, yy, pr * ((i == 0) and (y <= 0 and 1.0 or 0.7) or (1 - 0.86 * t ^ 1.6))}
  end
  br:reload(p, 0.95); br:gesture(pts, {wobble=0.07})
end
-- Twice, the second time on dry paint, over the very same strands: one coat of a single strand is thin, and thin it
-- is lighter and bluer than Kit's ink (four blacks tried against Kit's strip, attempts/tail-*.png: Kit's own
-- blue-black, laid thick, is the only one that is Kit's colour; bone black is a brown black beside it).
for coat = 1, 2 do
  -- at the fold, a strand for each of Kit's (measured on the strip's last row: five dark runs with paper between)
  for _, q in ipairs({{648.7, 4.6}, {656.4, 4.0}, {661.0, 4.0}, {672.0, 4.6}, {677.3, 2.2}, {684.7, 3.4}}) do
    strand(q[1] + 0.5, -2.5, 52 + 30 * rnd:at01(q[1] * 3.3, 4.1), q[2], ink, -0.06 - 0.04 * rnd:at01(q[1] * 1.7, 9))
  end
  for i = 1, 62 do
    local r1, r2, r3, r4 = rnd:at01(i * 2.9, 1.3), rnd:at01(i * 1.3 + 40, 7.7), rnd:at01(i * 4.7, 21.9), rnd:at01(i * 3.7 + 11, 33.3)
    local y = 10 + (END - 36) * r1
    local u = (r2 * 2 - 1) * 0.92                                                                    -- spread across the band, so that paper shows between them as it does in Kit's
    local len = math.min(24 + 44 * r4, END + 7 * r3 - y)
    local w = 1.7 + 1.5 * rnd:at01(i * 5.1, 50.5)
    if len > 10 then strand(cx(y) + half(y) * u, y, len, w, ink, -0.035 - 0.06 * r3) end
  end
  -- single hairs, some of them outside the band
  for i = 1, 64 do
    local r1, r2, r4 = rnd:at01(i * 3.1 + 60, 2.2), rnd:at01(i * 1.9 + 90, 5.5), rnd:at01(i * 2.3, 71.7)
    local y = 2 + (END - 22) * r1
    local u = (r2 * 2 - 1) * 1.28
    local len = math.min(16 + 30 * r4, END + 12 * r2 - y)
    if len > 8 then strand(cx(y) + half(y) * u, y, len, 1.2, ink, -0.05 - 0.07 * r4) end
  end
  dry_all({{660, 60}, {648, 200}, {646, 300}})
end
