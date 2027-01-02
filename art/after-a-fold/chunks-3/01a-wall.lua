-- THE TONE MAP, largest shapes first. The hall through the doorway is the lightest thing in the picture. The wall
-- is the big quiet mass: a warm and a cool of one value broken into each other, a little darker to the right and
-- high up, and not blended flat. The floor is a step down, and from where I sit the table hides nearly all of it.
function lay(m, p, opt)
  opt = opt or {}
  for pass = 1, (opt.passes or 2) do
    work(m * NH, {hand="body", tool={kind="filbert", width=opt.w or 16, lay=2.3}, pile=p, piles=opt.piles, coverage=opt.cov or 2.7, clip=true, angle=opt.angle or 0, angle_jitter=opt.jitter or 0.1,
             length=opt.length or {60, 160}, mix_jitter=opt.mj or 0.03, fill=true})
    if opt.at then dry_all(opt.at) end
  end
end
function ext(a, b, k) return {a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k} end
BL, BR = PW(-3, WY, 0), PW(5, WY, 0)
doorway = poly{PW(DX0, WY, 0), PW(DX1, WY, 0), PW(DX1, WY, DH), PW(DX0, WY, DH)}
leafm = poly{PW(DX1, WY, 0), PW(EX, EY, 0), PW(EX, EY, DH), PW(DX1, WY, DH)}
wallm = poly{{-50, -50}, {1050, -50}, BR, BL} - doorway - leafm
tA, tB, tC = PW(-1.2, 1.05, TZ), PW(0.70, 1.05, TZ), PW(0.70, 0.45, TZ)
tablem = poly{ext(tB, tA, 3), tB, ext(tB, tC, 6), {-200, 1500}}
floorm = poly{BL, BR, {1200, 1500}, {-200, 1500}} - tablem - leafm - doorway
hallfloor = poly{PW(-1, WY, 0), PW(3, WY, 0), PW(3, WY + 1.6, 0), PW(-1, WY + 1.6, 0)} * doorway
patchm = poly{PW(DX0, WY, 0), PW(1.2, WY, 0), PW(0.62, 1.0, 0), PW(-0.2, 1.0, 0)} * floorm
vshadow = poly{PW(0.99, WY, 0), PW(1.13, WY, 0), PW(0.56, 1.0, 0), PW(0.32, 1.0, 0)} * patchm
print(string.format("table far edge %.0f..%.0f, wall base at x=500: %.0f, doorway %.0f..%.0f top %.0f", tA[2], tB[2], (BL[2] + BR[2]) / 2, PW(DX0, WY, 0)[1], PW(DX1, WY, 0)[1], PW(DX0, WY, DH)[2]))
WALL_W = pile{{"lead white", 8}, {"raw umber", 0.75}, {"yellow ochre", 0.4}, name="wall, warm"}                                                   -- about 200,178,155
WALL_C = pile{{"lead white", 8}, {"bone black", 0.1}, {"viridian", 0.06}, {"yellow ochre", 0.1}, {"raw umber", 0.15}, name="wall, cool"}          -- 185,183,179
WALL_D = pile{{"lead white", 6}, {"raw umber", 0.9}, {"bone black", 0.2}, {"yellow ochre", 0.2}, name="wall, where the light thins"}             -- 170,153,144
HALL = pile{{"lead white", 10}, {"Naples yellow", 0.3}, {"yellow ochre", 0.06}, name="the hall"}                                                  -- 234,222,177
HALL_F = pile{{"lead white", 8}, {"yellow ochre", 1.0}, {"raw umber", 0.3}, name="the hall's floor"}                                              -- 226,194,151
FLOOR = pile{{"lead white", 2.5}, {"raw umber", 2}, {"burnt sienna", 0.5}, {"yellow ochre", 0.6}, {"bone black", 0.3}, name="floor"}             -- 146,117,99
FLOOR_D = pile{{"lead white", 1.6}, {"raw umber", 2.2}, {"burnt sienna", 0.6}, {"yellow ochre", 0.4}, {"bone black", 0.5}, name="floor, darker"} -- 125,100,88
PATCH = pile{{"lead white", 6}, {"yellow ochre", 1.4}, {"raw umber", 0.6}, name="the hall's light on the floor"}                                 -- 217,180,133
PATCH_S = pile{{"lead white", 3.5}, {"raw umber", 1.6}, {"yellow ochre", 0.8}, {"bone black", 0.15}, name="their shadow in it"}                  -- 168,139,114
wn = noise{seed=11, octaves=3, period=420}
WALL_OPT = {passes=1, w=22, angle=1.2, jitter=0.9, length={50, 150}, mj=0.05, at={{200, 300}, {900, 600}, {300, 700}},
    piles={{WALL_W, 1}, {WALL_C, function(x, y) return 1.6 * clamp(wn(x, y) * 2.2 - 0.6, 0, 1) end},
           {WALL_D, function(x, y) return 0.9 * clamp((x - 560) / 600, 0, 1) + 0.7 * clamp((260 - y) / 400, 0, 1) end}}}
lay(wallm, WALL_W, WALL_OPT)
