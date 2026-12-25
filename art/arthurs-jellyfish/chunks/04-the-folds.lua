-- The folds of the bell: five of them fanning from the crown to the rim, where the gold pools. Third step of gold.
function fold(rx, ry, mx, my, w)                      -- from the crown, bowing through (mx, my), down to the rim at (rx, ry)
  return ribbon(tipped{{0, -122}, {mx * 0.55, -122 + (my + 122) * 0.45}, {mx, my}, {(mx + rx) / 2, (my + ry) / 2 + 4}, {rx, ry}}, {w * 0.35, w * 0.8, w, w * 0.75, w * 0.3}):soften(8)
end
folds = fold(-114, 50, -108, -24, 15) + fold(-66, 42, -62, -44, 27) + fold(-6, 34, -8, -52, 21) + fold(50, 38, 44, -48, 26) + fold(108, 54, 98, -30, 13)
broken = noise{seed=7, period=38, octaves=2}        -- no fold is whole: the points gather in runs and let go
folds = folds * screen
stipple(folds:map(function(v) return v > 0.05 and 1 or 0 end), {pile=G3, width=3.2, coverage=function(x, y) return folds:at(x, y) * (0.15 + 1.0 * broken:at01(x, y) ^ 1.5) end,
        pressure={0.45, 0.85}, cluster=0.2, clip=screen, seed=12})
