-- That is a sheep. One pale lump with stick legs, no head to speak of, and a shadow in hard slabs. Paint it out:
-- the dark under the piano above the floor line, boards below it. Then wait for the black to dry before anything else.
wait(4 * 24 * 60)
gone = cat:grow(14) + poly({{330, 500}, {440, 512}, {560, 520}, {660, 524}, {740, 506}, {815, 545}, {790, 585}, {700, 552}, {560, 546}, {430, 548}, {325, 528}}, true):grow(8)
work(gone * rect(0, 0, W, FY - 1), {hand="body", pile=ebony, angle=0, angle_jitter=0.1, coverage=2.8, fill=true, length={20, 60}, edge="soft"})
work(gone * rect(0, FY + 1, W, H), {hand="body", tool={kind="filbert", width=12}, angle=function(x, y) return math.atan(y - HY + 30, x - 500) end, angle_jitter=0.05,
     coverage=2.6, fill=true, length={30, 90}, edge="lost",
     piles={{wood_lit, function(x, y) return clamp(1 - (y - FY) / 90, 0.1, 1) end}, {wood_mid, 0.5}, {warm, 0.9}}})
days = 0
while (drying(520, 465) ~= "dry" or drying(520, 520) ~= "dry") and days < 150 do wait(3 * 24 * 60); days = days + 3 end
print("waited " .. days .. " days")
-- seams again through the mended boards, and the pedals
for k = -9, 9 do
  local X = k * 9 + 2.5
  local x1, x2 = on_floor(X, FY + 1), on_floor(X, 600)
  if x1 > 300 and x1 < 840 then
    fine:reload(seam, 0.8)
    fine:gesture({{x1, FY + 1, 0.15}, {on_floor(X, 520), 520, 0.3}, {on_floor(X, 560), 560, 0.42}, {x2, 600, 0.55}}, {wobble=0.5})
  end
end
for _, X in ipairs{-10.5, 2.5} do
  local px = sx(X, 104)
  local pb = brush("round", 13); pb:load(brass_d, 1); pb:stroke({{px, GAP - 6}, {px + 0.5, GAP + 10}, {px, GAP + 22}}, {pressure={0.6, 0.95}})
  local pl = brush("round", 9); pl:load(brass, 1); pl:stroke({{px - 1, GAP - 3}, {px - 1, GAP + 20}}, {pressure={0.5, 0.9}})
  fine:reload(glint, 0.9); fine:stroke({{px - 3.5, GAP + 9}, {px - 3, GAP + 20}}, {pressure=0.6})
  fine:reload(seam, 0.8); fine:stroke({{px - 7, FY + 1.5}, {px + 9, FY + 2}}, {pressure=0.45})
end
