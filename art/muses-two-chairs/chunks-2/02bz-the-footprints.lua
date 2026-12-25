-- THE FOOTPRINTS: bare feet through the dew, where the board is its own dark again. Three of them going from the
-- far chair off toward where I stand: a heel, the outer edge, the ball, five toes, the big toe on the inside.
-- (Shoes left two blobs each, which were stains. Toes are what says foot.)
PRINT = pile{{"lead white", 2.2}, {"bone black", 1.6}, {"cobalt blue", 0.45}, {"raw umber", 0.45}, name="a footprint"}    -- a step under the boards, no more
function paint_feet()
  for _, ft in ipairs(FEET) do
    local m = rect(0, 0, 0, 0)
    for _, pad in ipairs(ft.pads) do m = m + poly(pad, true) end
    m = m * FLOOR
    if m:area() > 20 then
      work(m:soften(1.8), {hand="detail", tool={kind="filbert", width=3, lay=1.5}, pile=PRINT, coverage=2.0, angle=ft.angle, angle_jitter=0.3, length={5, 14}, mix_jitter=0.05, fill=true})
      blend((m:grow(1.3) - m:shrink(1.3)) * FLOOR, {angle=ft.angle})
      for _, t in ipairs(ft.toes) do
        if FLOOR:at(t[1], t[2]) > 0.5 then
          local tb = brush{kind="round", width=math.max(1.6, t[3] * 2.1), lay=1.6}
          tb:reload(PRINT, 0.7); tb:touch(t[1], t[2], {pressure=0.6})
        end
      end
    end
  end
end
paint_feet()
dry_all{{700, 900}, {660, 880}, {740, 1040}}
