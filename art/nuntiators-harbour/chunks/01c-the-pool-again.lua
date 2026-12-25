-- A second sitting on the pool of light. Blended wet over the dark ground it came up blotched, the blender lifting
-- the light paint and letting the dark through (attempts/p3.png). So: let the first layer dry, lay the lit wood again
-- over it with a smaller brush, and blend that once along the boards.
local days = 0
while (drying(570, 630) ~= "dry" or drying(400, 600) ~= "dry" or drying(750, 650) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
wait(4 * 24 * 60)
local lit = mask(function(x, y) if y < EDGE_Y + 4 then return 0 end; return L_at(x, y) > 0.085 and 1 or 0 end)
work(lit, {hand="body", tool="filbert 12", pile=DK_L,
           piles={{DK_D, function(x, y) return clamp(1 - L_at(x, y) / 0.16, 0, 1) end},
                  {DK_M, function(x, y) return clamp(1 - math.abs(L_at(x, y) - 0.2) / 0.22, 0, 1) end},
                  {DK_L, function(x, y) return clamp(1 - math.abs(L_at(x, y) - 0.52) / 0.3, 0, 1) end},
                  {DK_H, function(x, y) return clamp((L_at(x, y) - 0.55) / 0.4, 0, 1) end}},
           coverage=3, clip=true, edge="lost", angle=0, angle_jitter=0.03, length={30, 70}, mix_jitter=0.02, fill=true})
blend(lit:grow(20), {angle=0})
-- "The wood beyond the saucer stays dry." Dry wood gives nothing back; it shows its grain where the light is.
-- A few long thin strokes a little darker than the wood, into the wet paint so they are soft.
GRAIN = pile{{"bone black", 0.8}, {"raw umber", 2}, {"burnt sienna", 1.2}, {"yellow ochre", 0.5}, name="grain"}
work(lit, {hand="body", tool={kind="rigger", width=1.6, point=0.5}, pile=GRAIN, coverage=0.035,
           angle=0, angle_jitter=0.01, length={160, 400}, pressure={0.15, 0.3}, curve={0.01, 0.03}, clip=DESKM, seed=41})
