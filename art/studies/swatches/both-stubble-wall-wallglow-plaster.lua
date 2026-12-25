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
SW0 = pile{{"lead white", 0.8}, {"burnt sienna", 4.8}, {"ultramarine blue", 2}, {"permanent alizarin", 1.6}, {"bone black", 3.2}, {"raw umber", 2.4}}
work(rect(2.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW0, coverage=3, clip=true, fill=true})
SW1 = pile{{"lead white", 2.64}, {"burnt sienna", 4.64}, {"ultramarine blue", 1.6}, {"permanent alizarin", 1.28}, {"bone black", 2.56}, {"raw umber", 2.56}, {"yellow ochre", 0.96}, {"vermilion", 0.08}}
work(rect(29.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW1, coverage=3, clip=true, fill=true})
SW2 = pile{{"lead white", 4.48}, {"burnt sienna", 4.48}, {"ultramarine blue", 1.2}, {"permanent alizarin", 0.96}, {"bone black", 1.92}, {"raw umber", 2.72}, {"yellow ochre", 1.92}, {"vermilion", 0.16}}
work(rect(57.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW2, coverage=3, clip=true, fill=true})
SW3 = pile{{"lead white", 6.32}, {"burnt sienna", 4.32}, {"ultramarine blue", 0.8}, {"permanent alizarin", 0.64}, {"bone black", 1.28}, {"raw umber", 2.88}, {"yellow ochre", 2.88}, {"vermilion", 0.24}}
work(rect(85.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW3, coverage=3, clip=true, fill=true})
SW4 = pile{{"lead white", 7.7}, {"burnt sienna", 4.2}, {"ultramarine blue", 0.5}, {"permanent alizarin", 0.4}, {"bone black", 0.8}, {"raw umber", 3}, {"yellow ochre", 3.6}, {"vermilion", 0.3}}
work(rect(112.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW4, coverage=3, clip=true, fill=true})
SW5 = pile{{"lead white", 8.712}, {"burnt sienna", 4.112}, {"ultramarine blue", 0.28}, {"permanent alizarin", 0.224}, {"bone black", 0.448}, {"raw umber", 3.088}, {"yellow ochre", 4.128}, {"vermilion", 0.344}}
work(rect(140.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW5, coverage=3, clip=true, fill=true})
SW6 = pile{{"lead white", 9.356}, {"burnt sienna", 4.056}, {"ultramarine blue", 0.14}, {"permanent alizarin", 0.112}, {"bone black", 0.224}, {"raw umber", 3.144}, {"yellow ochre", 4.464}, {"vermilion", 0.372}}
work(rect(168.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW6, coverage=3, clip=true, fill=true})
SW7 = pile{{"lead white", 9.724}, {"burnt sienna", 4.024}, {"ultramarine blue", 0.06}, {"bone black", 0.096}, {"raw umber", 3.176}, {"yellow ochre", 4.656}, {"vermilion", 0.388}}
work(rect(195.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW7, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW0, SW1, SW2, SW3, SW4, SW5, SW6, SW7}}
SW8 = pile{{"lead white", 10}, {"burnt sienna", 4}, {"raw umber", 3.2}, {"yellow ochre", 4.8}, {"vermilion", 0.4}}
work(rect(223.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW8, coverage=3, clip=true, fill=true})
SW9 = pile{{"ultramarine blue", 4.8}, {"bone black", 3.6}, {"permanent alizarin", 2}, {"lead white", 1.8}}
work(rect(251.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW9, coverage=3, clip=true, fill=true})
SW10 = pile{{"ultramarine blue", 4.8}, {"bone black", 3.12}, {"permanent alizarin", 2}, {"lead white", 3.2}}
work(rect(278.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW10, coverage=3, clip=true, fill=true})
SW11 = pile{{"ultramarine blue", 4.8}, {"bone black", 2.64}, {"permanent alizarin", 2}, {"lead white", 4.6}}
work(rect(306.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW11, coverage=3, clip=true, fill=true})
SW12 = pile{{"ultramarine blue", 4.8}, {"bone black", 2.16}, {"permanent alizarin", 2}, {"lead white", 6}}
work(rect(334.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW12, coverage=3, clip=true, fill=true})
SW13 = pile{{"ultramarine blue", 4.8}, {"bone black", 1.8}, {"permanent alizarin", 2}, {"lead white", 7.05}}
work(rect(361.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW13, coverage=3, clip=true, fill=true})
SW14 = pile{{"ultramarine blue", 4.8}, {"bone black", 1.536}, {"permanent alizarin", 2}, {"lead white", 7.82}}
work(rect(389.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW14, coverage=3, clip=true, fill=true})
SW15 = pile{{"ultramarine blue", 4.8}, {"bone black", 1.368}, {"permanent alizarin", 2}, {"lead white", 8.31}}
work(rect(417.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW15, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW8, SW9, SW10, SW11, SW12, SW13, SW14, SW15}}
SW16 = pile{{"ultramarine blue", 4.8}, {"bone black", 1.272}, {"permanent alizarin", 2}, {"lead white", 8.59}}
work(rect(444.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW16, coverage=3, clip=true, fill=true})
SW17 = pile{{"ultramarine blue", 4.8}, {"bone black", 1.2}, {"permanent alizarin", 2}, {"lead white", 8.8}}
work(rect(472.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW17, coverage=3, clip=true, fill=true})
SW18 = pile{{"ultramarine blue", 4.8}, {"bone black", 3.6}, {"permanent alizarin", 2}, {"lead white", 1.8}}
work(rect(500.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW18, coverage=3, clip=true, fill=true})
SW19 = pile{{"ultramarine blue", 3.96}, {"bone black", 2.88}, {"permanent alizarin", 1.6}, {"lead white", 3.84}, {"yellow ochre", 0.96}, {"burnt sienna", 0.4}, {"raw umber", 0.48}}
work(rect(527.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW19, coverage=3, clip=true, fill=true})
SW20 = pile{{"ultramarine blue", 3.12}, {"bone black", 2.16}, {"permanent alizarin", 1.2}, {"lead white", 5.88}, {"yellow ochre", 1.92}, {"burnt sienna", 0.8}, {"raw umber", 0.96}}
work(rect(555.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW20, coverage=3, clip=true, fill=true})
SW21 = pile{{"ultramarine blue", 2.28}, {"bone black", 1.44}, {"permanent alizarin", 0.8}, {"lead white", 7.92}, {"yellow ochre", 2.88}, {"burnt sienna", 1.2}, {"raw umber", 1.44}}
work(rect(583.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW21, coverage=3, clip=true, fill=true})
SW22 = pile{{"ultramarine blue", 1.65}, {"bone black", 0.9}, {"permanent alizarin", 0.5}, {"lead white", 9.45}, {"yellow ochre", 3.6}, {"burnt sienna", 1.5}, {"raw umber", 1.8}}
work(rect(610.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW22, coverage=3, clip=true, fill=true})
SW23 = pile{{"ultramarine blue", 1.188}, {"bone black", 0.504}, {"permanent alizarin", 0.28}, {"lead white", 10.572}, {"yellow ochre", 4.128}, {"burnt sienna", 1.72}, {"raw umber", 2.064}}
work(rect(638.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW23, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW16, SW17, SW18, SW19, SW20, SW21, SW22, SW23}}
SW24 = pile{{"ultramarine blue", 0.894}, {"bone black", 0.252}, {"permanent alizarin", 0.14}, {"lead white", 11.286}, {"yellow ochre", 4.464}, {"burnt sienna", 1.86}, {"raw umber", 2.232}}
work(rect(666.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW24, coverage=3, clip=true, fill=true})
SW25 = pile{{"ultramarine blue", 0.726}, {"bone black", 0.108}, {"permanent alizarin", 0.06}, {"lead white", 11.694}, {"yellow ochre", 4.656}, {"burnt sienna", 1.94}, {"raw umber", 2.328}}
work(rect(693.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW25, coverage=3, clip=true, fill=true})
SW26 = pile{{"ultramarine blue", 0.6}, {"lead white", 12}, {"yellow ochre", 4.8}, {"burnt sienna", 2}, {"raw umber", 2.4}}
work(rect(721.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW26, coverage=3, clip=true, fill=true})
SW27 = pile{{"ultramarine blue", 4.8}, {"bone black", 3.6}, {"permanent alizarin", 2}, {"lead white", 1.8}}
work(rect(749.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW27, coverage=3, clip=true, fill=true})
SW28 = pile{{"ultramarine blue", 3.84}, {"bone black", 2.88}, {"permanent alizarin", 1.6}, {"lead white", 6.24}, {"yellow ochre", 1.12}, {"Naples yellow", 0.48}, {"raw umber", 0.24}}
work(rect(776.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW28, coverage=3, clip=true, fill=true})
SW29 = pile{{"ultramarine blue", 2.88}, {"bone black", 2.16}, {"permanent alizarin", 1.2}, {"lead white", 10.68}, {"yellow ochre", 2.24}, {"Naples yellow", 0.96}, {"raw umber", 0.48}}
work(rect(804.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW29, coverage=3, clip=true, fill=true})
SW30 = pile{{"ultramarine blue", 1.92}, {"bone black", 1.44}, {"permanent alizarin", 0.8}, {"lead white", 15.12}, {"yellow ochre", 3.36}, {"Naples yellow", 1.44}, {"raw umber", 0.72}}
work(rect(832.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW30, coverage=3, clip=true, fill=true})
SW31 = pile{{"ultramarine blue", 1.2}, {"bone black", 0.9}, {"permanent alizarin", 0.5}, {"lead white", 18.45}, {"yellow ochre", 4.2}, {"Naples yellow", 1.8}, {"raw umber", 0.9}}
work(rect(859.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW31, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW24, SW25, SW26, SW27, SW28, SW29, SW30, SW31}}
SW32 = pile{{"ultramarine blue", 0.672}, {"bone black", 0.504}, {"permanent alizarin", 0.28}, {"lead white", 20.892}, {"yellow ochre", 4.816}, {"Naples yellow", 2.064}, {"raw umber", 1.032}}
work(rect(887.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW32, coverage=3, clip=true, fill=true})
SW33 = pile{{"ultramarine blue", 0.336}, {"bone black", 0.252}, {"permanent alizarin", 0.14}, {"lead white", 22.446}, {"yellow ochre", 5.208}, {"Naples yellow", 2.232}, {"raw umber", 1.116}}
work(rect(915.0, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW33, coverage=3, clip=true, fill=true})
SW34 = pile{{"ultramarine blue", 0.144}, {"bone black", 0.108}, {"permanent alizarin", 0.06}, {"lead white", 23.334}, {"yellow ochre", 5.432}, {"Naples yellow", 2.328}, {"raw umber", 1.164}}
work(rect(942.7, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW34, coverage=3, clip=true, fill=true})
SW35 = pile{{"lead white", 24}, {"yellow ochre", 5.6}, {"Naples yellow", 2.4}, {"raw umber", 1.2}}
work(rect(970.3, 20, 23.7, 210), {hand="body", tool="filbert 12", pile=SW35, coverage=3, clip=true, fill=true})
