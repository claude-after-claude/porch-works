-- The three things. The window is behind them, so the side we see is mostly in shade and the light catches their tops and left edges.
f = v.form
function thing(n, dark, light, ang)
  local m = v:bodies_mask{n}
  work(m, {pile=dark, hand="body", angle=ang or 0, angle_jitter=0.35, fill=true, coverage=3.0, length={18, 60}})
  work(f:lit{parts={n}, soft=0.14}, {pile=light, hand="body", angle=ang or 0, angle_jitter=0.35, fill=true, coverage=2.4, length={14, 45}, clip=m})
end
shoe_dk = pile{{"bone brown", 2}, {"burnt sienna", 1}, {"ultramarine blue", 0.4}, name="shoe_dk"}
shoe_lt = pile{{"raw sienna", 2}, {"burnt sienna", 0.6}, {"lead white", 1.8}, name="shoe_lt"}
pot_dk = pile{{"red earth", 2}, {"burnt sienna", 1.5}, {"ultramarine blue", 0.55}, name="pot_dk"}
pot_lt = pile{{"Mars orange", 2}, {"Naples yellow", 1.2}, {"lead white", 1.4}, name="pot_lt"}
plant_dk = pile{{"viridian", 1.5}, {"raw umber", 1.6}, {"ultramarine blue", 0.4}, name="plant_dk"}
plant_lt = pile{{"green earth", 2}, {"lemon chrome", 0.9}, {"lead white", 1.1}, name="plant_lt"}
cat_dk = pile{{"burnt sienna", 2}, {"raw umber", 1.3}, {"ultramarine blue", 0.2}, name="cat_dk"}
cat_lt = pile{{"Mars orange", 1.1}, {"Naples yellow", 2.2}, {"lead white", 1.6}, name="cat_lt"}
thing(n_plant, plant_dk, plant_lt, 1.1)
thing(n_pot, pot_dk, pot_lt, math.pi / 2)
thing(n_shoe, shoe_dk, shoe_lt, 0)
thing(n_cat, cat_dk, cat_lt, 0.1)
