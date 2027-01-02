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
SW0 = pile{{"vermilion", 2}, {"red earth", 1}, {"bone black", 1.2}}
work(rect(2.0, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"vermilion", 3}, {"red earth", 1}, {"bone black", 0.7}}
work(rect(101.6, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"vermilion", 3}, {"lead white", 0.3}, {"raw umber", 0.6}, {"bone black", 0.3}}
work(rect(201.2, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"vermilion", 2.5}, {"lead white", 2.5}, {"yellow ochre", 0.8}, {"raw umber", 0.5}}
work(rect(300.8, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"vermilion", 1.2}, {"yellow ochre", 2}, {"lead white", 1.6}, {"viridian", 0.5}, {"raw umber", 0.5}}
work(rect(400.4, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"vermilion", 1.5}, {"yellow ochre", 2}, {"lead white", 1.2}, {"viridian", 0.3}, {"raw umber", 0.3}}
work(rect(500.0, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"vermilion", 1}, {"yellow ochre", 1.5}, {"lead white", 1}, {"viridian", 0.8}, {"bone black", 0.2}}
work(rect(599.6, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"lead white", 6}, {"yellow ochre", 2}, {"vermilion", 0.5}, {"viridian", 0.3}}
work(rect(699.2, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"lead white", 4}, {"yellow ochre", 2}, {"vermilion", 0.8}, {"viridian", 0.4}}
work(rect(798.8, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
SW9 = pile{{"vermilion", 1}, {"lead white", 3}, {"bone black", 0.3}}
work(rect(898.4, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW9, coverage=3, clip=true, fill=true})
