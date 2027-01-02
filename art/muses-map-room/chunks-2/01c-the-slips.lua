-- THE SLIPS stuffed into the holes: each one touch, in a tone the place allows. Most holes have some; a few are bare.
dry_all({{150, 300}, {850, 300}, {300, 120}, {700, 480}, {500, 200}})
SLIP_L = pile{{"lead white", 3}, {"raw umber", 1.5}, {"yellow ochre", 0.7}, {"bone black", 0.5}, name="slip, lit"}
SLIP_M = pile{{"lead white", 2}, {"raw umber", 2}, {"yellow ochre", 0.5}, {"bone black", 1.1}, name="slip, half lit"}
SLIP_D = pile{{"lead white", 1}, {"raw umber", 2}, {"bone black", 2}, name="slip, in the dark"}
local sd = 41
local function rnd() sd = (sd * 1103515245 + 12345) % 2147483648; return sd / 2147483648 end
function WP(a, z, o) local t = math.rad(a); return proj((RW - (o or 0)) * math.sin(t), (RW - (o or 0)) * math.cos(t), z) end
local dab = brush{kind="filbert", width=4.4, lay=2.3}
local count = 0
for a = -63, 54, COLS do
  for k = 0, 13 do
    local z0 = k * ROWH
    if rnd() < 0.86 then
      local n = 1 + math.floor(rnd() * 4.5)
      for i = 1, n do
        -- a folded slip seen end on: a short pale line lying in the hole, the next one on top of it, none quite level
        local a0 = a + COLS * (0.14 + 0.3 * rnd()); local len = COLS * (0.22 + 0.36 * rnd())
        local zz = z0 + ROWH * (0.17 + 0.11 * (i - 1) + 0.04 * rnd()); local tilt = ROWH * 0.16 * (rnd() - 0.5)
        if zz < z0 + ROWH * 0.8 then
          local p0, p1 = WP(a0, zz), WP(math.min(a0 + len, a + COLS * 0.9), zz + tilt)
          if p0[1] > -10 and p0[1] < 1010 and p0[2] > -10 and p0[2] < 1260 and tablem:at(p0[1], p0[2]) < 0.5 and tablem:at(p1[1], p1[2]) < 0.5 then
            local g = (spill(a0, zz) + 1.2 * near_bulb(p0[1], p0[2])) * (0.5 + 0.5 * rnd())
            local p = (g > 0.5) and SLIP_L or ((g > 0.24) and SLIP_M or SLIP_D)
            dab:reload(p, 0.8); dab:stroke({p0, p1}, {pressure=0.4 + 0.25 * rnd()})
            count = count + 1
          end
        end
      end
    end
  end
end
print("slips", count)
