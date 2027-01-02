-- WHISKERS: the lamp is behind it, so what stands out past the face is lit. A few, thin, each one stroke.
clear()
local wp = mix("whisk")
local p, s = F.pad, F.cat_scale
local function wh(ang, len, bend)
  local c, sn = math.cos(ang), math.sin(ang)
  line({{p[1] + c * 4 * s, p[2] + sn * 4 * s}, {p[1] + c * len * 0.55 * s - sn * bend * s, p[2] + sn * len * 0.55 * s + c * bend * s}, {p[1] + c * len * s, p[2] + sn * len * s + bend * 1.5 * s}}, wp, 1.2, {ends=0.2, load=0.3, wobble=0.05})
end
wh(math.pi + 0.06, 62, 3); wh(math.pi - 0.20, 68, 4); wh(math.pi - 0.42, 54, 5)
