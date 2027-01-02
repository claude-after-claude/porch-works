-- THE RECESS. It has no light of its own. What light there is has come through the glass, so every face of the stone
-- is lightest where it meets the pane and goes down toward me, and the room I stand in, which is never seen, is the
-- darkest tone in the picture. A picture hung on a wall lights nothing; this is how I mean to say the shelves are out
-- there.
ST_K = pile{{"bone black", 3}, {"raw umber", 1}, name="room"}                                                        -- 28,26,22
ST_D = pile{{"bone black", 2}, {"raw umber", 2}, {"burnt sienna", 0.2}, {"lead white", 1}, {"yellow ochre", 0.2}, name="stone dark"}       -- 71,62,58
RV_L = pile{{"bone black", 1.3}, {"raw umber", 1.8}, {"lead white", 2.2}, {"yellow ochre", 0.6}, name="reveal lit"}            -- about 105,92,80
SL_M = pile{{"lead white", 2.2}, {"raw umber", 1.1}, {"bone black", 0.9}, {"yellow ochre", 0.6}, name="sill middle"}           -- about 105,94,82
SL_L = pile{{"lead white", 4.6}, {"raw umber", 0.8}, {"bone black", 0.4}, {"yellow ochre", 0.9}, name="sill lit"}              -- about 152,134,108
XR_ = 0.55                                                     -- half the recess's width, metres
INNER_Y = CY + (GY1 - CY) * (ZG / ZW)                                        -- the sill's inner edge, toward the room
-- where the recess's four arrises (glass corner out toward me) leave the canvas
function out(gx, gy)                                           -- from a glass corner along its arris to the canvas edge
  local dx, dy = gx - CX, gy - CY
  local t = 1e9
  if dx < 0 then t = math.min(t, (0 - CX) / dx) elseif dx > 0 then t = math.min(t, (1000 - CX) / dx) end
  if dy < 0 then t = math.min(t, (0 - CY) / dy) end
  t = math.min(t, ZG / ZW)
  return {CX + dx * t, CY + dy * t}
end
local tl, tr, bl, br = out(GX0, GY0), out(GX1, GY0), out(GX0, GY1), out(GX1, GY1)
print(string.format("arrises leave at (%.0f,%.0f) (%.0f,%.0f) (%.0f,%.0f) (%.0f,%.0f); sill's inner edge y = %.0f", tl[1], tl[2], tr[1], tr[2], bl[1], bl[2], br[1], br[2], INNER_Y))
SOFFITM = poly({{GX0, GY0}, {GX1, GY0}, tr, tl})
LREVM = poly({{GX0, GY0}, {GX0, GY1}, bl, {0, bl[2]}, {0, 0}, tl})
RREVM = poly({{GX1, GY0}, {GX1, GY1}, br, {1000, br[2]}, {1000, 0}, tr})
SILLM = poly({{GX0, GY1}, {GX1, GY1}, br, {1000, INNER_Y}, {0, INNER_Y}, bl})
ROOMM = rect(0, INNER_Y, 1000, 1200 - INNER_Y)
-- how far a point of each face is from the glass, metres
function d_left(x, y) return clamp(ZG - F * XR_ / math.max(CX - x, 1), 0, 1) end
function d_right(x, y) return clamp(ZG - F * XR_ / math.max(x - CX, 1), 0, 1) end
function d_soffit(x, y) return clamp(ZG - F * 0.4 / math.max(CY - y, 1), 0, 1) end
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
