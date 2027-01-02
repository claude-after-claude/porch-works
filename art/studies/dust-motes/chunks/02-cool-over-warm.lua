-- When the browns are dry: the cool greys over them. Three tries at keeping the brown visible between strokes all
-- failed the same way (holes the size of a hand; scumbled bricks; a mosaic of light and dark dabs): his wall is
-- QUIET. Its life is a slow change of value across it and the exactness of the value, not a texture. So: closed,
-- even strokes, each dip nearly the same, then a blender over it.
local days = 0
while (drying(300, 400) ~= "dry" or drying(500, 1000) ~= "dry" or drying(800, 150) ~= "dry" or drying(400, 830) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
print("browns dry after " .. days .. " days")
C_DARK = pile{{"lead white", 2}, {"bone black", 1.3}, {"cobalt blue", 0.12}}                  -- 67,74,80
C_MID  = pile{{"lead white", 4}, {"bone black", 1.0}, {"cobalt blue", 0.12}}                  -- 96,104,111
C_MID2 = pile{{"lead white", 6}, {"bone black", 0.9}, {"cobalt blue", 0.12}}                  -- 112,120,128
N_MID  = pile{{"lead white", 4}, {"bone black", 1.0}, {"raw umber", 0.4}}                     -- 105,104,108
N_DARK = pile{{"lead white", 2.4}, {"bone black", 1.2}, {"raw umber", 0.5}}                   -- about 82,81,84
local small = {kind="filbert", width=12}
-- the floor, level strokes: the dark band keeps its brown-black; grey-blue comes in below it, lighter to the right
local fm = rect(0, FLOORY + 30, 1000, 1175 - FLOORY - 30)
local function f_in(x, y) return smoothstep(FLOORY + 30, FLOORY + 110, y) end
work(fm, {hand="body", tool=small, pile=C_MID,
          piles={{C_DARK, function(x, y) return 1.15 - f_in(x, y) * (0.25 + clamp((x - 150) / 600, 0, 0.75)) end}, {C_MID, function(x, y) return f_in(x, y) * (0.25 + clamp((x - 150) / 600, 0, 0.75)) end}},
          coverage=2.3, clip=true, angle=0, angle_jitter=0.12, length={40, 100}, mix_jitter=0.06, fill=true, seed=1})
blend(fm, {angle=0})
-- the walls left of the door, and the door: upright strokes of neutral grey, darker against the window and under the
-- cornice, cooler and lighter low down and where the beam lies across the door
local wm = rect(0, 86, 562, FLOORY - 88) + rect(575, 222, 355, FLOORY - 225)
local function beam(x, y) if x < 575 then return 0 end; local d = (y - 250) - (x - 560) * 1.5; return clamp(1 - math.abs(d) / 130, 0, 1) end
local function cool(x, y) return math.max(beam(x, y) * 0.8, (x < 562) and w_low(x, y) or 0) end
work(wm, {hand="body", tool=small, pile=N_MID,
          piles={{N_DARK, function(x, y) return (x < 562) and w_dk(x, y) * 1.2 or 0.1 end}, {N_MID, function(x, y) return 1 - cool(x, y) end}, {C_MID2, cool}},
          coverage=2.3, clip=true, angle=math.pi / 2, angle_jitter=0.2, length={40, 100}, mix_jitter=0.06, fill=true, seed=2})
blend(wm, {angle=math.pi / 2})
