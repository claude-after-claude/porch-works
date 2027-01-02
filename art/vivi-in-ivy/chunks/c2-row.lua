-- the poem has a whole line of "vivivivi…": a row of small strokes under the name, plain, no leaves
row = nil
local y0, y1, x = 800, 850, 112
while x < 880 do
  local v = ribbon({{x, y0}, {x + 18, y1}, {x + 36, y0}}, 4)
  local i = ribbon({{x + 54, y0}, {x + 54, y1}}, 4)
  row = row and (row + v + i) or (v + i)
  x = x + 78
end
work(row, {pile=vine, hand="detail", fill=true, coverage=1.8, length={8, 20}})
