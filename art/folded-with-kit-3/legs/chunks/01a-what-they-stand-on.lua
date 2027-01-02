-- WHAT THEY STAND ON: there is no floor, only where each thing touches it. A soft warm grey under each wheel and under
-- the cat, darkest at the touch (nuntiator, of the chair on the porch: "a touch of dark under each foot").
clear()
local s1, s2, s3 = mix("sh1"), mix("sh2"), mix("sh3")
local G = 652
local function under(cx, rx)
  lay(ellipse(cx, G + 1.6, rx, 4.4):soften(3), s1, {w=3, passes=1, length={6, 14}, angle=0, cov=2.2, jitter=0.05})
  lay(ellipse(cx, G + 0.9, rx * 0.6, 2.2):soften(1.6), s2, {w=2, passes=1, length={4, 10}, angle=0, cov=2.4, jitter=0.05})
  line({{cx - rx * 0.3, G + 0.5}, {cx + rx * 0.3, G + 0.5}}, s3, 1.5, {load=0.6, ends=0.5, wobble=0.04})
end
under(187, 21); under(341, 21); under(423, 21); under(550, 29)
under(643, 12); under(744, 60)
dry_all({{187, 654}, {744, 654}})
