-- then the chair, far parts first; each part takes the sun's colour or the shade's by where it stands
-- a thing is in the sun or not by where it stands on the boards; then each part by which way it faces
WOOD_T = pile{{"yellow ochre", 2.5}, {"raw umber", 0.7}, {"lead white", 1.2}, {"burnt sienna", 0.2}, name="chair, its top faces"}
local function wood(m, at, top) lay(m, top and WOOD_T or (top == false and WOOD_D or WOOD_L), {w=5, angle=math.pi / 2, at={at}}) end
for _, i in ipairs{1, 2, 6, 5} do local b = parts[i]; wood(ribbon({CP(b[1], b[2], b[3]), CP(b[4], b[5], b[6])}, b[7] * 400), CP((b[1] + b[4]) / 2, (b[2] + b[5]) / 2, (b[3] + b[6]) / 2)) end
wood(poly{CP(-0.21, -0.21, 0.45), CP(0.21, -0.21, 0.45), CP(0.21, 0.21, 0.45), CP(-0.21, 0.21, 0.45)}, CP(0, 0, 0.45), true)
for _, i in ipairs{3, 4} do local b = parts[i]; wood(ribbon({CP(b[1], b[2], b[3]), CP(b[4], b[5], b[6])}, b[7] * 400), CP(b[1], b[2], 0.2)) end
