function tree_mask()
  local function hedge(x) return 167 + 5 * math.sin(x * 0.05) + 3 * math.sin(x * 0.13 + 1) + 2 * math.sin(x * 0.31 + 2) end
  local m = below(hedge)
  for _, e in ipairs{{800, 148, 46, 26}, {772, 128, 24, 22}, {800, 112, 28, 24}, {828, 122, 24, 22}, {812, 94, 16, 14}, {786, 100, 15, 13}, {846, 142, 18, 16}, {756, 150, 16, 14},
                     {990, 150, 44, 30}, {984, 116, 30, 28}, {992, 84, 22, 24}, {986, 56, 15, 20}, {990, 36, 9, 14}} do m = m + ellipse(e[1], e[2], e[3], e[4]) end
  local holes = rect(0, 0, 0, 0)
  for _, e in ipairs{{786, 119, 2.6, 3.6}, {823, 137, 3.2, 2.3}, {767, 143, 2.1, 3.0}, {806, 128, 1.8, 2.4}, {741, 181, 1.7, 7}, {866, 182, 1.9, 8}, {873, 179, 1.2, 5}, {905, 184, 1.5, 6}, {700, 182, 1.4, 6}, {948, 172, 1.6, 5}} do holes = holes + ellipse(e[1], e[2], e[3], e[4]) end
  return ((m * rect(0, 0, 1000, HZ + 12) * BEYOND):roughen(3.5, 10, 7) - holes) end
TREEM = tree_mask()
lay(TREEM, TREES, {w=6, angle=UP, jitter=0.5, mj=0.06, length={10, 30}, cov=3, piles={{TREES, function(x, y) return math.max(0.004, clamp((HZ - y) / 60 + 0.2, 0, 1)) end}, {TREES_D, function(x, y) return math.max(0.004, clamp(1 - (HZ - y) / 60, 0, 1)) end}}})
blend((TREEM:grow(2) - TREEM:shrink(1.5)) * rect(0, 0, 1000, 150), {angle=UP})
dry_all{{800, 150}, {990, 120}}
-- and the wood once more where the pale ground showed through it as specks
for _, n in ipairs{"far", "near"} do
  lay(CH[n].wood_dark, WOOD_D, {w=3.5, angle=UP, jitter=0.3, length={12, 40}, cov=2.6, mj=0.03})
  lay(CH[n].wood_west, WOOD_W, {w=3, angle=UP, jitter=0.15, length={12, 40}, cov=2.4, mj=0.04})
end
dry_all{{480, 520}, {250, 700}}
