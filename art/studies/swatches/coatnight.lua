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
SW0 = pile{{"vermilion", 0.6}, {"permanent alizarin", 1.6}, {"raw umber", 0.8}, {"ultramarine blue", 0.3}}
work(rect(2.0, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"vermilion", 0.8}, {"permanent alizarin", 1.2}, {"raw umber", 1.2}, {"ultramarine blue", 0.2}}
work(rect(101.6, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"vermilion", 0.5}, {"permanent alizarin", 1.5}, {"bone black", 0.25}, {"ultramarine blue", 0.15}}
work(rect(201.2, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"Indian red", 1.5}, {"permanent alizarin", 1}, {"ultramarine blue", 0.25}}
work(rect(300.8, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"vermilion", 1}, {"burnt sienna", 1}, {"raw umber", 1}, {"ultramarine blue", 0.4}}
work(rect(400.4, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"carmine lake", 1.5}, {"vermilion", 0.5}, {"raw umber", 0.8}, {"ultramarine blue", 0.25}}
work(rect(500.0, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"vermilion", 2}, {"chrome yellow", 0.35}, {"yellow ochre", 0.4}, {"lead white", 0.3}}
work(rect(599.6, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"orange vermilion", 2}, {"chrome yellow", 0.3}, {"lead white", 0.4}}
work(rect(699.2, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"vermilion", 2}, {"orange chrome", 0.8}, {"lead white", 0.5}}
work(rect(798.8, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
SW9 = pile{{"red lead", 1.5}, {"vermilion", 1.5}, {"lead white", 0.3}}
work(rect(898.4, 20, 95.6, 210), {hand="body", tool="filbert 12", pile=SW9, coverage=3, clip=true, fill=true})
