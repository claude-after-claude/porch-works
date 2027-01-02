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
SW0 = pile{{"burnt sienna", 3}, {"Indian red", 1}, {"bone black", 0.3}}
work(rect(2.0, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"burnt sienna", 3}, {"Indian red", 0.6}, {"raw umber", 0.5}, {"bone black", 0.5}}
work(rect(28.2, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"burnt sienna", 3}, {"permanent alizarin", 0.4}, {"bone black", 0.6}, {"yellow ochre", 0.4}}
work(rect(54.4, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"yellow ochre", 3}, {"cadmium yellow", 0.4}, {"burnt sienna", 0.3}, {"lead white", 0.6}}
work(rect(80.6, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"yellow ochre", 3}, {"raw sienna", 1}, {"cadmium yellow", 0.3}, {"lead white", 0.8}}
work(rect(106.8, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"yellow ochre", 3}, {"Indian yellow", 0.3}, {"burnt sienna", 0.25}, {"lead white", 1}}
work(rect(133.1, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"yellow ochre", 3}, {"lead white", 1.5}, {"burnt sienna", 0.25}}
work(rect(159.3, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"yellow ochre", 3}, {"lead white", 2.6}, {"burnt sienna", 0.2}}
work(rect(185.5, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"lead white", 6}, {"yellow ochre", 1.4}, {"Naples yellow", 0.5}, {"burnt sienna", 0.1}}
work(rect(211.7, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
SW9 = pile{{"lead white", 10}, {"raw umber", 0.3}, {"burnt sienna", 0.15}, {"yellow ochre", 0.1}}
work(rect(237.9, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW9, coverage=3, clip=true, fill=true})
SW10 = pile{{"lead white", 10}, {"burnt sienna", 0.25}, {"raw umber", 0.15}, {"cobalt blue", 0.02}}
work(rect(264.1, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW10, coverage=3, clip=true, fill=true})
SW11 = pile{{"orange chrome", 3}, {"cadmium yellow", 1}}
work(rect(290.3, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW11, coverage=3, clip=true, fill=true})
SW12 = pile{{"orange chrome", 3}, {"burnt sienna", 0.6}}
work(rect(316.5, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW12, coverage=3, clip=true, fill=true})
SW13 = pile{{"orange chrome", 2}, {"burnt sienna", 2}, {"raw umber", 0.3}}
work(rect(342.7, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW13, coverage=3, clip=true, fill=true})
SW14 = pile{{"cadmium yellow", 2}, {"vermilion", 1}}
work(rect(368.9, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW14, coverage=3, clip=true, fill=true})
SW15 = pile{{"lead white", 5}, {"yellow ochre", 1.2}, {"burnt sienna", 0.5}, {"vermilion", 0.1}}
work(rect(395.2, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW15, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW8, SW9, SW10, SW11, SW12, SW13, SW14, SW15}}
SW16 = pile{{"lead white", 3}, {"yellow ochre", 1.4}, {"burnt sienna", 0.9}, {"vermilion", 0.2}}
work(rect(421.4, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW16, coverage=3, clip=true, fill=true})
SW17 = pile{{"lead white", 1.6}, {"yellow ochre", 1.6}, {"burnt sienna", 1.6}, {"vermilion", 0.25}, {"raw umber", 0.2}}
work(rect(447.6, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW17, coverage=3, clip=true, fill=true})
SW18 = pile{{"burnt sienna", 3}, {"yellow ochre", 1.2}, {"raw umber", 0.6}, {"vermilion", 0.2}, {"lead white", 0.3}}
work(rect(473.8, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW18, coverage=3, clip=true, fill=true})
SW19 = pile{{"burnt sienna", 3}, {"raw umber", 1.4}, {"yellow ochre", 0.5}, {"bone black", 0.25}}
work(rect(500.0, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW19, coverage=3, clip=true, fill=true})
SW20 = pile{{"burnt sienna", 2.4}, {"raw umber", 1.6}, {"bone black", 0.8}}
work(rect(526.2, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW20, coverage=3, clip=true, fill=true})
SW21 = pile{{"lead white", 1.6}, {"vermilion", 0.5}, {"burnt sienna", 1.4}, {"yellow ochre", 0.8}}
work(rect(552.4, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW21, coverage=3, clip=true, fill=true})
SW22 = pile{{"burnt sienna", 1.2}, {"raw umber", 1.6}, {"bone black", 0.5}, {"lead white", 1.2}, {"yellow ochre", 0.4}}
work(rect(578.6, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW22, coverage=3, clip=true, fill=true})
SW23 = pile{{"bone black", 2.6}, {"raw umber", 1.6}, {"burnt sienna", 0.4}}
work(rect(604.8, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW23, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW16, SW17, SW18, SW19, SW20, SW21, SW22, SW23}}
SW24 = pile{{"bone black", 1.2}, {"raw umber", 2}, {"burnt sienna", 0.9}}
work(rect(631.1, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW24, coverage=3, clip=true, fill=true})
SW25 = pile{{"raw umber", 2}, {"burnt sienna", 1.2}, {"bone black", 0.5}, {"yellow ochre", 0.5}}
work(rect(657.3, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW25, coverage=3, clip=true, fill=true})
SW26 = pile{{"bone black", 3}, {"raw umber", 0.6}}
work(rect(683.5, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW26, coverage=3, clip=true, fill=true})
SW27 = pile{{"bone black", 3}, {"raw umber", 0.8}, {"lead white", 0.5}}
work(rect(709.7, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW27, coverage=3, clip=true, fill=true})
SW28 = pile{{"bone black", 2}, {"raw umber", 0.8}, {"lead white", 1.1}}
work(rect(735.9, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW28, coverage=3, clip=true, fill=true})
SW29 = pile{{"cadmium yellow", 3}, {"yellow ochre", 1}, {"lead white", 0.4}}
work(rect(762.1, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW29, coverage=3, clip=true, fill=true})
SW30 = pile{{"lead white", 2}, {"vermilion", 0.6}, {"cadmium yellow", 1.4}}
work(rect(788.3, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW30, coverage=3, clip=true, fill=true})
SW31 = pile{{"lead white", 2}, {"magenta", 0.5}, {"vermilion", 0.5}}
work(rect(814.5, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW31, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW24, SW25, SW26, SW27, SW28, SW29, SW30, SW31}}
SW32 = pile{{"lead white", 1.5}, {"rose madder", 1.5}, {"vermilion", 0.4}}
work(rect(840.7, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW32, coverage=3, clip=true, fill=true})
SW33 = pile{{"bone black", 1.5}, {"burnt sienna", 1.5}, {"raw umber", 1}}
work(rect(866.9, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW33, coverage=3, clip=true, fill=true})
SW34 = pile{{"lead white", 8}, {"raw umber", 0.5}, {"bone black", 0.1}}
work(rect(893.2, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW34, coverage=3, clip=true, fill=true})
SW35 = pile{{"lead white", 3}, {"bone black", 0.6}, {"raw umber", 0.5}}
work(rect(919.4, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW35, coverage=3, clip=true, fill=true})
SW36 = pile{{"lead white", 3}, {"vermilion", 0.4}, {"rose madder", 0.5}, {"raw umber", 0.2}}
work(rect(945.6, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW36, coverage=3, clip=true, fill=true})
SW37 = pile{{"lead white", 5}, {"raw umber", 0.8}, {"burnt sienna", 0.2}, {"bone black", 0.1}}
work(rect(971.8, 20, 22.2, 210), {hand="body", tool="filbert 12", pile=SW37, coverage=3, clip=true, fill=true})
