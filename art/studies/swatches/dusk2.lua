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
SW0 = pile{{"lead white", 8}, {"Naples yellow", 0.5}, {"yellow ochre", 0.15}, {"raw umber", 0.2}, {"cobalt blue", 0.12}}
work(rect(2.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"lead white", 8}, {"Naples yellow", 0.9}, {"burnt sienna", 0.1}, {"raw umber", 0.12}, {"cobalt blue", 0.05}}
work(rect(85.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"lead white", 6}, {"cobalt blue", 0.2}, {"viridian", 0.06}, {"raw umber", 0.3}, {"Naples yellow", 0.2}}
work(rect(168.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"lead white", 9}, {"bone black", 0.6}, {"cobalt blue", 0.4}, {"raw umber", 0.35}}
work(rect(251.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"lead white", 12}, {"bone black", 0.4}, {"cobalt blue", 0.35}, {"raw umber", 0.3}, {"Naples yellow", 0.2}}
work(rect(334.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"lead white", 6.5}, {"bone black", 0.9}, {"cobalt blue", 0.5}, {"raw umber", 0.4}}
work(rect(417.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"yellow ochre", 1.2}, {"raw umber", 2}, {"bone black", 1.4}, {"lead white", 0.4}}
work(rect(500.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"yellow ochre", 2.2}, {"raw umber", 1.6}, {"bone black", 0.9}, {"lead white", 0.5}, {"burnt sienna", 0.2}}
work(rect(583.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"yellow ochre", 2.6}, {"raw umber", 1.2}, {"bone black", 0.5}, {"lead white", 0.9}, {"burnt sienna", 0.2}}
work(rect(666.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
SW9 = pile{{"yellow ochre", 1.2}, {"raw umber", 2}, {"bone black", 1.6}, {"burnt sienna", 0.2}}
work(rect(749.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW9, coverage=3, clip=true, fill=true})
SW10 = pile{{"viridian", 0.5}, {"bone black", 1.8}, {"raw umber", 1}, {"yellow ochre", 0.3}, {"lead white", 0.5}}
work(rect(832.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW10, coverage=3, clip=true, fill=true})
SW11 = pile{{"bone black", 2}, {"cobalt blue", 0.3}, {"raw umber", 0.5}, {"lead white", 0.4}}
work(rect(915.0, 20, 79.0, 210), {hand="body", tool="filbert 12", pile=SW11, coverage=3, clip=true, fill=true})
