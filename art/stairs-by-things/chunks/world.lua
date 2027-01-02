-- the staircase, as a surface nobody will paint: nine steps, 18 cm up and 28 cm deep, starting 2 m ahead
RISE, GO, Z0, NSTEPS = 0.18, 0.28, 2.0, 9
function stair(X, Z) return RISE * clamp(math.floor((Z - Z0) / GO) + 1, 0, NSTEPS) end
function tread(k, X, back) return X, Z0 + (k - 1) * GO + (back or 0.5) * GO end   -- a point on step k's tread
w = world{eye=1.5, fov=48, horizon=330, ground=stair, sun={azimuth=AZ or 140, elevation=EL or 38}}
