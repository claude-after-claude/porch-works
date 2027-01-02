--@ blend-at-masks
--@ blend-feather
--@ box every
--@ brush-skim
--@ calls-agree
--@ drain
--@ drawing-optics
--@ engine 9
--@ full-palette-refuses
--@ glaze-film
--@ knife-skim
--@ limbs-join-nearest
--@ liquid-film-levels
--@ palette-carried-paint
--@ paper
--@ pastel-current-heap
--@ rag-lift
--@ reload-finite
--@ sealed-drawing-guide

--@ chunk
canvas{size=300, aspect=4, linen=13, seed=1, ground={{pile={{"lead white", 3}, {"raw umber", 1}}, um=90, apply="brush"}}}
SW0 = pile{{"orange chrome", 1}, {"yellow ochre", 2}, {"burnt sienna", 1}, {"lead white", 1.5}, {"raw umber", 0.2}}
work(rect(2.0, 20, 328.0, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"lead white", 8}, {"yellow ochre", 1.6}, {"orange chrome", 0.2}, {"burnt sienna", 0.15}}
work(rect(334.0, 20, 328.0, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"orange chrome", 0.8}, {"yellow ochre", 2}, {"burnt sienna", 1.2}, {"lead white", 2}, {"raw umber", 0.3}}
work(rect(666.0, 20, 328.0, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
