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
SW0 = pile{{"lead white", 2.2}, {"viridian", 0.9}, {"raw umber", 0.7}, {"yellow ochre", 0.8}, {"bone black", 0.35}}
work(rect(2.0, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"lead white", 2.2}, {"viridian", 1.2}, {"raw umber", 0.5}, {"yellow ochre", 1}, {"bone black", 0.3}}
work(rect(112.7, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"viridian", 1.4}, {"raw umber", 0.7}, {"yellow ochre", 0.7}, {"bone black", 0.6}, {"lead white", 0.8}}
work(rect(223.3, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"viridian", 1.8}, {"yellow ochre", 0.9}, {"bone black", 0.7}, {"lead white", 0.6}}
work(rect(334.0, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"lead white", 5}, {"chrome yellow", 0.3}, {"viridian", 0.5}, {"yellow ochre", 0.6}}
work(rect(444.7, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"lead white", 5}, {"chrome yellow", 0.4}, {"viridian", 0.8}, {"yellow ochre", 0.3}}
work(rect(555.3, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"lead white", 6}, {"yellow ochre", 1}, {"viridian", 0.4}, {"Naples yellow", 0.6}}
work(rect(666.0, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"lead white", 2.2}, {"raw umber", 2}, {"yellow ochre", 0.9}, {"burnt sienna", 0.5}, {"bone black", 0.55}}
work(rect(776.7, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"lead white", 2.2}, {"raw umber", 1.6}, {"burnt sienna", 1}, {"yellow ochre", 0.6}, {"bone black", 0.55}}
work(rect(887.3, 20, 106.7, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
