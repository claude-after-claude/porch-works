-- THE CHAIR: seat 42 cm square, 45 up; back to 92; turned to face the yard
CX, CY, CA = 0.56, 0.34, math.rad(-28)
function C(u, v, z) local c, s = math.cos(CA), math.sin(CA); return CX + u * c - v * s, CY + u * s + v * c, z end
function CP(u, v, z) local x, y, zz = C(u, v, z); return P(x, y, zz) end
function CS(u, v, z) local x, y, zz = C(u, v, z); return SHD(x, y, zz) end
function in_sun(p) return sunm:at(p[1], p[2]) > 0.5 end
-- its shadow first, as one shape: every part's shadow on the boards
parts = {}
local function bar(u0, v0, z0, u1, v1, z1, w) parts[#parts + 1] = {u0, v0, z0, u1, v1, z1, w} end
bar(-0.21, -0.21, 0, -0.21, -0.21, 0.92, 0.042); bar(0.21, -0.21, 0, 0.21, -0.21, 0.92, 0.042)       -- back posts
bar(-0.21, 0.21, 0, -0.21, 0.21, 0.45, 0.042); bar(0.21, 0.21, 0, 0.21, 0.21, 0.45, 0.042)           -- front legs
bar(-0.21, -0.21, 0.88, 0.21, -0.21, 0.88, 0.05); bar(-0.21, -0.21, 0.64, 0.21, -0.21, 0.64, 0.04)   -- back rails
local shm = poly{CS(-0.21, -0.21, 0.45), CS(0.21, -0.21, 0.45), CS(0.21, 0.21, 0.45), CS(-0.21, 0.21, 0.45)}          -- the seat's shadow
for _, b in ipairs(parts) do shm = shm + ribbon({CS(b[1], b[2], b[3]), CS(b[4], b[5], b[6])}, b[7] * 400) end
shm = shm + poly{CS(-0.17, -0.21, 0.92), CS(0.13, -0.21, 0.92), CS(0.14, -0.21, 0.50), CS(-0.16, -0.21, 0.55)}        -- the cloth's
-- a shadow is the shade: the same three mixes, laid the same way, so the two read as one thing
lay(shm * sunm, S1, {w=10, angle=BOARD, length={50, 140}, mj=0.22, piles={{S1, 1}, {S2, 0.8}, {S3, 0.7}}, at={SHD(C(0, 0, 0.45))}})
dry_all({SHD(C(0, 0, 0.45)), CP(0, 0, 0.45)})
