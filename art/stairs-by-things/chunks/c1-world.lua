-- The staircase as a surface nobody will paint: steps 18 cm up and 28 cm deep, seen from a low chair in the hall.
-- The light is a window on the landing, ahead and to the left, so everything on the stairs throws its shadow down toward us.
RISE, GO, Z0, NSTEPS = 0.18, 0.28, 1.3, 9
function stair(X, Z) return RISE * clamp(math.floor((Z - Z0) / GO) + 1, 0, NSTEPS) end
w = world{eye=1.15, fov=56, horizon=300, ground=stair, sun={azimuth=332, elevation=31}}
yn, yb = {}, {}                    -- canvas rows: the front edge and the back edge of each tread (yb[0] is where the floor meets the first riser)
for k = 0, 7 do yn[k] = w:project(0, RISE * k, Z0 + (k - 1) * GO)[2]; yb[k] = w:project(0, RISE * k, Z0 + k * GO)[2] end
function on_tread(x, y)
  if y >= yb[0] then return 1 end
  for k = 1, 6 do if y <= yn[k] and y >= yb[k] then return 1 end end
  return 0
end
function on_riser(x, y) return 1 - on_tread(x, y) end
function at_step(k, X, back) return w:spot_at(X, Z0 + (k - 1) * GO + (back or 0.5) * GO) end
-- the shoe, on the lowest tread
s = at_step(1, -0.16, 0.45)
shoe = body.block(s:p(0, 0.02, 0), s:size(0.29, 0.04, 0.105), s:m(0.015))
         :union(body.ellipsoid(s:p(-0.075, 0.085, 0), s:size(0.07, 0.07, 0.048)))
         :union(body.ellipsoid(s:p(0.055, 0.055, 0), s:size(0.095, 0.036, 0.047)))
w, n_shoe = w:place(s, shoe)
-- the pot, two steps up
s = at_step(3, 0.2, 0.5)
w, n_pot = w:place(s, body.block(s:p(0, 0.09, 0), s:size(0.2, 0.18, 0.2), s:m(0.035)):union(body.block(s:p(0, 0.185, 0), s:size(0.235, 0.035, 0.235), s:m(0.012))))
w, n_plant = w:place(s, body.ellipsoid(s:p(0.01, 0.37, 0), s:size(0.15, 0.17, 0.13)):rough(6, 120, 1))
-- the cat, asleep near the top
s = at_step(5, -0.3, 0.5)
cat = body.ellipsoid(s:p(0, 0.075, 0), s:size(0.175, 0.078, 0.09))
        :union(body.ellipsoid(s:p(0.15, 0.062, 0.03), s:size(0.058, 0.052, 0.052)))
        :union(body.ellipsoid(s:p(0.165, 0.115, 0.03), s:size(0.014, 0.03, 0.012)))
        :union(body.ellipsoid(s:p(0.125, 0.118, 0.03), s:size(0.014, 0.03, 0.012)))
cat = cat:union(body.block(s:p(-0.14, -0.045, 0.165), s:size(0.032, 0.17, 0.03), s:m(0.012)))   -- the tail, hanging over the edge of its step
w, n_cat = w:place(s, cat)
v = w:view()
print(n_shoe, n_pot, n_plant, n_cat)
for k = 0, 6 do print(k, yn[k], yb[k]) end
