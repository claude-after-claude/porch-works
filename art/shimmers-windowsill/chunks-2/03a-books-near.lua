-- THE SHELVES, inside the tones already there. Seen along their length, a wall of books is not a row of rectangles:
-- past the first metre each spine is a hair's width, and past the fourth there is nothing to paint but the tone and
-- the lines of the boards. So only the near bays get books, one straight touch each (the easel's own strokes wander
-- like hair: attempts/books-test.png), in a few close browns, in sets the way volumes stand, with gaps; the nearest in
-- their own colours and the next already a quarter gone into the haze.
local days = 0
while (drying(250, 400) ~= "dry" or drying(700, 500) ~= "dry" or drying(500, 950) ~= "dry") and days < 400 do wait(2 * 24 * 60); days = days + 2 end
palette{scrape={FL_N, ST_K, ST_D, RV_L, SL_M, SL_L}}
BK_U = pile{{"bone black", 0.6}, {"raw umber", 2}, {"burnt sienna", 1.0}, {"lead white", 0.3}, {"yellow ochre", 0.3}, name="book umber"}       -- about 92,70,58
BK_R = pile{{"burnt sienna", 2}, {"raw umber", 0.8}, {"yellow ochre", 0.4}, {"bone black", 0.2}, {"lead white", 0.15}, name="book red"}        -- about 118,74,56
BK_O = pile{{"yellow ochre", 2}, {"raw umber", 1.2}, {"burnt sienna", 0.4}, {"bone black", 0.3}, name="book ochre"}                           -- 153,116,82
BK_T = pile{{"raw umber", 1.5}, {"burnt sienna", 0.8}, {"yellow ochre", 0.6}, {"lead white", 2.2}, name="book tan"}                  -- 179,138,106
BK_K = pile{{"bone black", 1.8}, {"raw umber", 2.2}, {"burnt sienna", 0.9}, {"lead white", 0.2}, name="book dark"}                  -- about 62,50,43
near_set = {BK_U, BK_R, BK_O, BK_K, BK_T}
far_set = {}
farther_set = {}
for i, pl in ipairs(near_set) do far_set[i] = mix{{pl, 0.72}, {HAZE, 0.28}, name="far book " .. i} end
for _, i in ipairs{1, 2, 4} do farther_set[i] = mix{{near_set[i], 0.5}, {HAZE, 0.42}, {SH_M, 0.08}, name="farther book " .. i} end
farther_set[3], farther_set[5] = far_set[3], far_set[5]      -- sixteen heaps is all the board holds
odds = {0.30, 0.27, 0.22, 0.14, 0.07}                -- how often each: the pale tan is rare
function pick() local r, acc = rand(0, 1), 0; for i, o in ipairs(odds) do acc = acc + o; if r <= acc then return i end end; return 1 end
H0, PITCH, BAY = -1.35, 0.33, 0.9
brushes = {}
function flat(wd)
  local k = math.max(1, math.floor(wd / 1.5 + 0.5))
  if not brushes[k] then brushes[k] = brush{kind="flat", width=k * 1.5, lay=1.4} end
  return brushes[k]
end
nbooks = 0
function shelf_of_books(u, k, w0, w1, set, merge)   -- one board's books between two distances along a face
  local hb = H0 + PITCH * k
  local w = w0
  local run, rp, rh, rt = 0, 1, 0.24, 0.03
  while w < w1 do
    if run <= 0 then
      rp, rh, rt = pick(), rand(0.17, 0.285), rand(0.018, 0.05)
      run = rand(0, 1) < 0.3 and math.floor(rand(3, 8)) or 1  -- a set of volumes, or one book
    end
    run = run - 1
    local th = rt * merge
    local inbay = (w - 0.03) % BAY
    if inbay < 0.04 then w = w + (0.04 - inbay) end          -- step over an upright
    local a, b = LB(u, hb + 0.006, w), LB(u, hb + 0.006, w + th)
    local wd = math.abs(b[1] - a[1])
    local cx = (a[1] + b[1]) / 2
    if rand(0, 1) > 0.05 and cx > GX0 + wd / 2 and cx < GX1 - wd / 2 and wd > 0.7 then     -- one in twenty is a gap
      local top = LB(u, hb + rh + rand(-0.004, 0.004), w + th / 2)
      if top[2] < GY1 and a[2] > GY0 then
        local lean = (rand(0, 1) < 0.04) and wd * 1.6 or 0
        local br = flat(wd)
        br:reload(set[rp], 0.95)
        br:stroke({{cx, a[2]}, {cx + lean, top[2]}}, {pressure=rand(0.7, 0.85), ramps={0.03, 0.05}, clip=GLASS})
        nbooks = nbooks + 1
      end
    end
    w = w + th + 0.002
  end
end
for k = 0, 9 do shelf_of_books(UL, k, 0.075, 1.5, near_set, 1) end
