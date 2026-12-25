-- At full size the reflection was a post standing in the saucer (out/crop-saucer.jpg, first state): opaque, with a
-- chewed edge, and the lip round the saucer was a row of stitches where the brush ran dry at every stroke.
-- So: a thin dark veil over the column, twice, to sink it under the surface (rehearsed in attempts/veil-test.png,
-- where Prussian blue turned it teal; this one is black with a little cobalt); a few lines of dark water across it,
-- with its own colour slipped sideways at their ends, which is how water says a thing is only in it; and the lip
-- laid again as one band.
do local d2 = 0; while (drying(550, 850) ~= "dry" or drying(500, 760) ~= "dry") and d2 < 200 do wait(24 * 60); d2 = d2 + 1 end; wait(6 * 24 * 60) end
palette{scrape={PAPER, PAPER_G, PAPER_S, PAPER_K}}
VEILK = pile{{"bone black", 2}, {"cobalt blue", 0.3}, {"raw umber", 0.4}, medium=0.95, name="under the surface"}
local m0 = TUBE(0, 0, 0, true)
local lantern = poly(tube_ring(0, T_R * 0.9, true)):grow(2)
local col = TOWERM - lantern
work(col, {hand="glaze", pile=VEILK, coverage=1, angle=0, clip=col})
wait(6 * 24 * 60)
work(col * rect(0, m0[2] + 40, 1000, 400), {hand="glaze", pile=VEILK, coverage=1, angle=0.2, clip=col})
wait(6 * 24 * 60)
-- lines of water across it
TW_D = pile{{"lead white", 0.5}, {"yellow ochre", 0.6}, {"raw umber", 1.5}, {"bone black", 1.6}, {"cobalt blue", 0.3}, name="tower dim"}
local wb = brush{kind="rigger", width=2.6, point=0.5, lay=1.4}
local sb = brush{kind="rigger", width=2.2, point=0.6, lay=1.2}
local rows = {{52, -50, 30, 1}, {88, -20, 52, -1}, {118, -54, 12, 1}, {146, -30, 56, -1}}
for _, r in ipairs(rows) do
  local y = m0[2] + r[1]; local cx = m0[1] - r[1] * 0.1
  wb:reload(WATER_K, 0.9)
  wb:gesture({{cx + r[2], y, 0.2}, {cx + (r[2] + r[3]) / 2, y + 1.2, 0.6}, {cx + r[3], y, 0.2}}, {wobble=1.5, clip=WATERM})
  -- the column's colour, slipped out past its edge at the end of the line
  local ex = r[4] > 0 and (cx + 47) or (cx - 47)
  sb:reload(TW_D, 0.7)
  sb:gesture({{ex, y + 3, 0.15}, {ex + r[4] * 9, y + 3.6, 0.4}, {ex + r[4] * 20, y + 3, 0.1}}, {wobble=1, clip=WATERM})
end
-- the lip, as one band: lit blue round my side, the pale highlight colour round the far side
local outer_ring, inner_ring = poly(ring(R_LIP, H_LIP, 96)), poly(ring(R_LIP - 0.0028, H_LIP, 96))
local lipband = outer_ring - inner_ring
local fy = select(2, PR(0, H_LIP, SZ))
work(lipband, {hand="detail", tool={kind="round", width=3, lay=1.8}, pile=SB_L,
               piles={{SB_L, function(x, y) return clamp((y - fy + 30) / 60, 0, 1) end}, {SB_H, function(x, y) return clamp(1 - (y - fy + 30) / 60, 0, 1) * 0.8 end}},
               coverage=3, clip=true, length={8, 20}, fill=true})
