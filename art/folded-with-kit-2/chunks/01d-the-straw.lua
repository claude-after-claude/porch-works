-- THE STRAW and, under the bath, the waste pipe: tubes, lit down one side; rings and stripes go round them
clear(); group_mixes(F.slate)
for _, m in ipairs({STRAWM, PIPEM}) do
  fur(m, F.slate, F.slate.mass, {w=3.6, length={10, 28}, at=STRAW_AT})
  fur(m, F.slate, F.slate.fine, {w=1.8, length={6, 16}, at=STRAW_AT})
  fur(m, F.slate, F.slate.fine, {w=1.2, length={3, 9}, cov=2.4, kind="round", flow=FLOW2, at=STRAW_AT})
end
