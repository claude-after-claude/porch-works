-- the prints went on after the gaps and covered them, like stickers: the gaps again, only where a print lies
dry_all{{660, 880}, {740, 1040}}
local GB = {}
for _, pr in ipairs(PRINTS) do
  for k = math.floor((pr[2] - 0.17) / BW), math.ceil((pr[2] + 0.17) / BW) do
    local Y = k * BW
    local far = smooth((Y - 2.0) / 2.2)
    local w = clamp(SC(0.9, Y, 0) * 0.009, 0.55, 4.5)
    local a, b = PW(pr[1] - 0.13, Y, 0), PW(pr[1] + 0.13, Y, 0)
    if a[2] < H + 20 then
      local wk = math.floor(w * 2 + 0.5) / 2; GB[wk] = GB[wk] or brush{kind="round", width=wk, lay=1.0}
      GB[wk]:reload(FLOOR_D, 0.8); GB[wk]:stroke({a, b}, {clip=FLOOR, pressure=0.5 - 0.24 * far, ramps={0.0, 0.0}})
    end
  end
end
dry_all{{660, 880}, {740, 1040}}
