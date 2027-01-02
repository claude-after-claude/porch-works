-- THE FRONT SKATE, from under the boot up: sole, plate, trucks and wheels. Short strokes that follow each part round.
-- BY HAND, before anything else of this skate: the far wheel of its rear pair. The photograph shows that truck with
-- one wheel only, where the three others show two; a looker who knew nothing saw it at once ("appears single and
-- slightly misshapen"). The near wheel and the truck are painted over most of it.
clear()
do
  local wd, wm = mix("wheeld"), mix("wheelm")
  local cx, cy, r = 433.5, 620.5, 20.5
  lay(ellipse(cx, cy, r, r + 0.5), wd, {w=3, passes=2, length={6, 14}, angle=UP, cov=3.0, at={{cx + 12, cy}}})
  local arc = {}
  for k = 0, 8 do local a = math.rad(-58 + 116 * k / 8); arc[#arc + 1] = {cx + (r - 2.6) * math.cos(a), cy + (r - 2.6) * math.sin(a)} end
  cord(arc, wm, 2.4, {per=4, load=0.7, ends=0.7})
  dry_all({{cx + 12, cy}})
end
clear(); zpaint("gearB", F.gearB.mass, {w=4, length={6, 16}})
clear(); zpaint("gearB", F.gearB.fine, {w=2.0, length={4, 11}})
clear(); zpaint("gearB", F.gearB.fine, {w=1.2, length={3, 8}, cov=2.2, kind="round"})
