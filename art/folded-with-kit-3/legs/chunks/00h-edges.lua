-- THE EDGE OF A HARD THING is drawn along, in long strokes, each in the mix found well inside it (build.py: F.edges).
-- Short separate strokes along the helmet's edge made bumps at regular intervals, and Clement circled them (29 Dec).
function edges(tag, o)
  o = o or {}
  local w = o.w or 1.7; local br = brush{kind="round", width=w}; local pr = br:pressure_for(w)
  for _, zn in ipairs({"gear" .. tag, "boot" .. tag}) do
    clear(); local FP = zmixes(zn)
    for _, r in ipairs(F.edges) do
      if r.z == zn and #r.pts >= 2 then
        local g = {}
        for i, q in ipairs(r.pts) do g[#g + 1] = {q[1], q[2], pr * ((i == 1 or i == #r.pts) and 0.8 or 1.0)} end
        br:reload(FP[r.k + 1], 0.8); br:gesture(g, {wobble=0.03})
      end
    end
    dry_all(F[zn].at)
  end
end
-- a long line by hand, in pieces that overlap, so that the brush does not run dry
function cord(pts, p, w, o)
  o = o or {}
  local i = 1
  while i < #pts do
    local e = math.min(i + (o.per or 3), #pts); local piece = {}
    for q = i, e do piece[#piece + 1] = pts[q] end
    line(piece, p, w, {load=o.load or 0.8, ends=o.ends or 0.9, wobble=o.wobble or 0.05})
    i = e
  end
end
