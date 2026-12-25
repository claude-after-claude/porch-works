-- THE RECESS, deep and narrow now. It has no light of its own. What light there is has come through the glass, so every face of the stone
-- is lightest where it meets the pane and goes down toward me, and the room I stand in, which is never seen, is the
-- darkest tone in the picture. A picture hung on a wall lights nothing; this is how I mean to say the shelves are out
-- there.
ST_K = pile{{"bone black", 3}, {"raw umber", 1}, name="room"}                                                        -- 28,26,22
ST_D = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.2}, {"lead white", 1}, {"yellow ochre", 0.2}, name="stone dark"}       -- 71,62,58
RV_L = pile{{"bone black", 1.3}, {"raw umber", 1.8}, {"lead white", 2.2}, {"yellow ochre", 0.6}, name="reveal lit"}            -- about 105,92,80
SL_M = pile{{"lead white", 2.2}, {"raw umber", 1.0}, {"bone black", 0.8}, {"yellow ochre", 0.9}, {"burnt sienna", 0.1}, name="sill middle"}
SL_L = pile{{"lead white", 4.4}, {"raw umber", 0.7}, {"bone black", 0.35}, {"yellow ochre", 1.3}, {"burnt sienna", 0.1}, name="sill lit"}
XR_ = 0.30                                                     -- half the recess's width, metres
local k = ZG / ZW
AX0, AX1, AY0, AY1 = CX + (GX0 - CX) * k, CX + (GX1 - CX) * k, CY + (GY0 - CY) * k, CY + (GY1 - CY) * k   -- the recess's mouth, in the wall's face
INNER_Y = AY1
print(string.format("the recess opens in the wall from x %.0f to %.0f, y %.0f to %.0f", AX0, AX1, AY0, AY1))
SOFFITM = poly({{GX0, GY0}, {GX1, GY0}, {AX1, AY0}, {AX0, AY0}})
LREVM = poly({{GX0, GY0}, {GX0, GY1}, {AX0, AY1}, {AX0, AY0}})
RREVM = poly({{GX1, GY0}, {GX1, GY1}, {AX1, AY1}, {AX1, AY0}})
SILLM = poly({{GX0, GY1}, {GX1, GY1}, {AX1, AY1}, {AX0, AY1}})
ROOMM = rect(0, 0, AX0, 1200) + rect(AX1, 0, 1000 - AX1, 1200)   -- the wall's own face, either side: all there is of the room
-- how far a point of each face is from the glass, metres
function d_left(x, y) return clamp(ZG - F * XR_ / math.max(CX - x, 1), 0, 1) end
function d_right(x, y) return clamp(ZG - F * XR_ / math.max(x - CX, 1), 0, 1) end
function d_soffit(x, y) return clamp(ZG - F * 0.38 / math.max(CY - y, 1), 0, 1) end
function sill_xz(x, y) local z = F * (-SILL) / math.max(y - CY, 1); return (x - CX) * z / F, z end
function sill_pt(x, z) return P3(x, SILL, z) end
function sill_light(x, y)                                            -- 1 under the glass in the middle, about 0.35 in the near corners
  local wx, z = sill_xz(x, y)
  local d = clamp(ZG - z, 0, 1)
  local t = 1 - d / math.sqrt(d * d + 0.12)
  local side = clamp(math.min(wx + XR_, XR_ - wx) / 0.3, 0, 1)
  return t * (0.6 + 0.4 * side ^ 0.7) * (1 - 0.06 * wx / XR_)
end
function reveal(m, dfn, k)
  work(m, {hand="body", tool="filbert 20", pile=ST_D,
           piles={{RV_L, function(x, y) return k * clamp(1 - dfn(x, y) / 0.09, 0, 1) ^ 1.5 end},
                  {ST_D, function(x, y) local d = dfn(x, y); return clamp(1 - math.abs(d - 0.08) / 0.2, 0, 1) end},
                  {ST_K, function(x, y) return clamp((dfn(x, y) - 0.1) / 0.18, 0, 1) end}},
           coverage=3, clip=true, angle=math.pi / 2, angle_jitter=0.1, length={60, 150}, mix_jitter=0.03, fill=true})
end
reveal(LREVM, d_left, 1.0)
