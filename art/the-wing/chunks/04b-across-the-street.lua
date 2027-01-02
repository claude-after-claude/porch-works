-- ACROSS THE STREET, BY HAND (27 Dec, after Clement drew a line round "the weak SVG forms of the image"): sills, a
-- few glazing bars, the fence (a row is its gaps), all thinly loaded in tones a step from what they lie on; then
-- every branch of the bare trees over them, the thick wood dark and the finest wood in a greyer mix, a haze and not
-- ink. The thin pale boards (along the roof's slopes, at the corner, the hood's posts) are one stroke each, along
-- their length. (First rehearsal: full frames round every window in a pale mix were chalk outlines, SVG again.)
-- (the palette holds 16 piles: with the whole dark family on it, eleven since 28 Dec, these seven more were one too
-- many and a twenty-minute rehearsal stopped here. Only the darkest dark is needed: d00.)
clear()
do
  local tone = {trim=mix("trim"), board=mix("board"), fence=mix("fence"), bar=mix("bar"), barlit=mix("wind"), rafter=mix("rafter"), rafterw=mix("rafterw"), eaveedge=mix("eaveedge")}
  local ld = {trim=0.30, board=0.62, fence=0.30, bar=0.34, barlit=0.5, rafter=0.42, rafterw=0.42, eaveedge=0.4}
  for _, q in ipairs(F.far_lines) do
    if inbox(q[1], q[2]) then
      line({{q[1], q[2]}, {(q[1] + q[3]) / 2, (q[2] + q[4]) / 2}, {q[3], q[4]}}, tone[q[6]], math.max(q[5], 1.2), {ends=0.6, load=ld[q[6]], wobble=0.03})
    end
  end
  -- the boards dry before any wood crosses them: a thin twig drawn over a wet pale board took the board's paint and
  -- went under it (Clement's circle by the chimney, 27 Dec). The build already cuts each board where thick wood is.
  local at = {}
  for _, q in ipairs(F.far_lines) do
    if q[6] == "board" and inbox(q[1], q[2]) then at[#at + 1] = {(q[1] + q[3]) / 2, (q[2] + q[4]) / 2} end
  end
  if #at > 0 then dry_all(at) end
end
clear()
do
  local dk, tw = mix("d00"), mix("twig")
  for _, b in ipairs(F.branches) do
    local ondark, w = b[1], b[2]; local pts = {}
    for i = 3, #b, 2 do pts[#pts + 1] = {b[i], b[i + 1]} end
    if #pts >= 2 and w < 3.2 and inbox(pts[1][1], pts[1][2]) then      -- thicker wood is a piece of its own (01d), brushed along its length: drawn again here it was a black sausage
      if w < 0.8 then line(pts, (ondark == 1) and dk or tw, 1.2, {ends=0.6, load=(ondark == 1) and 0.24 or 0.30, wobble=0.04})   -- grey twigs on a dark wall were frost
      else line(pts, dk, math.max(w, 1.2), {ends=0.75, load=(w < 2.0) and 0.5 or 0.8, wobble=0.04}) end
    end
  end
end
