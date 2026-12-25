-- the gaps between the boards: near me a dark line, far off only a step down from the boards, then lost
local GB = {}
local k0 = math.ceil(0.9 / BW)
for k = k0, math.floor(YEND / BW) do
  local Y = k * BW
  local a, b = PW(0, Y, 0), PW(DEPTH, Y, 0)
  local dx, dy = b[1] - a[1], b[2] - a[2]; local n = math.sqrt(dx * dx + dy * dy); dx, dy = dx / n, dy / n
  local far = smooth((Y - 2.0) / 2.2)
  local w = clamp(SC(0.9, Y, 0) * 0.009, 0.55, 4.5)
  if true then
    local s = 0
    while s < n do
      local e = math.min(n, s + 55)
      local x0, y0, x1, y1 = a[1] + dx * s, a[2] + dy * s, a[1] + dx * e, a[2] + dy * e
      if not (x1 < -30 or x0 > 1030 or math.min(y0, y1) > H + 30) then
        local wk = math.floor(w * 2 + 0.5) / 2; GB[wk] = GB[wk] or brush{kind="round", width=wk, lay=1.0}; GB[wk]:reload(far > 0.5 and FLOOR_M or FLOOR_D, 0.8); GB[wk]:stroke({{x0, y0}, {x1, y1}}, {clip=FLOOR, pressure=(far > 0.5 and 0.42 or 0.5) - 0.24 * far, ramps={0.0, 0.0}})
      end
      s = e
    end
  end
end
dry_all{{700, 900}, {800, 600}}
