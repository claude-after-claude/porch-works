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
SW_g_a = pile{{"bone black", 3}, {"viridian", 0.6}, {"raw umber", 1.0}}
work(rect(2.0, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_a, coverage=3, clip=true, fill=true})
SW_g_b = pile{{"bone black", 2.2}, {"viridian", 0.8}, {"raw umber", 1.0}, {"lead white", 0.5}}
work(rect(47.5, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_b, coverage=3, clip=true, fill=true})
SW_g_c = pile{{"bone black", 1.6}, {"viridian", 0.9}, {"raw umber", 0.9}, {"lead white", 1.2}, {"yellow ochre", 0.2}}
work(rect(92.9, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_c, coverage=3, clip=true, fill=true})
SW_g_d = pile{{"bone black", 1.1}, {"viridian", 0.8}, {"raw umber", 0.7}, {"lead white", 2.2}, {"yellow ochre", 0.3}}
work(rect(138.4, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_d, coverage=3, clip=true, fill=true})
SW_g_e = pile{{"bone black", 0.8}, {"viridian", 0.6}, {"raw umber", 0.5}, {"lead white", 3.5}, {"yellow ochre", 0.3}}
work(rect(183.8, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_e, coverage=3, clip=true, fill=true})
SW_g_f = pile{{"bone black", 0.5}, {"viridian", 0.4}, {"raw umber", 0.3}, {"lead white", 5}, {"cobalt blue", 0.05}}
work(rect(229.3, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_g_f, coverage=3, clip=true, fill=true})
SW_f_a = pile{{"lead white", 2.5}, {"bone black", 1.0}, {"raw umber", 0.7}, {"viridian", 0.2}}
work(rect(274.7, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_f_a, coverage=3, clip=true, fill=true})
SW_f_b = pile{{"lead white", 4.5}, {"bone black", 0.7}, {"raw umber", 0.6}, {"viridian", 0.12}}
work(rect(320.2, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_f_b, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW_g_a, SW_g_b, SW_g_c, SW_g_d, SW_g_e, SW_g_f, SW_f_a, SW_f_b}}
SW_f_c = pile{{"lead white", 7}, {"bone black", 0.4}, {"raw umber", 0.5}, {"yellow ochre", 0.15}}
work(rect(365.6, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_f_c, coverage=3, clip=true, fill=true})
SW_f_d = pile{{"lead white", 10}, {"bone black", 0.2}, {"raw umber", 0.35}, {"yellow ochre", 0.1}}
work(rect(411.1, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_f_d, coverage=3, clip=true, fill=true})
SW_sky = pile{{"lead white", 10}, {"bone black", 0.25}, {"cobalt blue", 0.06}}
work(rect(456.5, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_sky, coverage=3, clip=true, fill=true})
SW_air = pile{{"lead white", 10}, {"cobalt blue", 0.02}}
work(rect(502.0, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_air, coverage=3, clip=true, fill=true})
SW_s_a = pile{{"cobalt blue", 0.5}, {"bone black", 2.2}, {"lead white", 0.8}, {"raw umber", 0.3}}
work(rect(547.5, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_s_a, coverage=3, clip=true, fill=true})
SW_s_b = pile{{"cobalt blue", 0.6}, {"bone black", 1.3}, {"lead white", 2.0}, {"raw umber", 0.2}}
work(rect(592.9, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_s_b, coverage=3, clip=true, fill=true})
SW_s_c = pile{{"cobalt blue", 0.5}, {"bone black", 0.7}, {"lead white", 4.0}, {"raw umber", 0.15}}
work(rect(638.4, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_s_c, coverage=3, clip=true, fill=true})
SW_w_a = pile{{"bone black", 2.2}, {"raw umber", 2}, {"burnt sienna", 0.5}}
work(rect(683.8, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_w_a, coverage=3, clip=true, fill=true})
--@ chunk
palette{scrape={SW_f_c, SW_f_d, SW_sky, SW_air, SW_s_a, SW_s_b, SW_s_c, SW_w_a}}
SW_w_b = pile{{"bone black", 1.0}, {"raw umber", 2}, {"burnt sienna", 0.9}, {"lead white", 0.6}}
work(rect(729.3, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_w_b, coverage=3, clip=true, fill=true})
SW_w_c = pile{{"raw umber", 1.5}, {"burnt sienna", 0.8}, {"yellow ochre", 0.6}, {"lead white", 2.2}}
work(rect(774.7, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_w_c, coverage=3, clip=true, fill=true})
SW_new = pile{{"lead white", 6}, {"yellow ochre", 0.9}, {"raw umber", 0.3}, {"Naples yellow", 0.3}}
work(rect(820.2, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_new, coverage=3, clip=true, fill=true})
SW_b_d = pile{{"raw umber", 2.2}, {"yellow ochre", 1.0}, {"bone black", 1.2}}
work(rect(865.6, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_b_d, coverage=3, clip=true, fill=true})
SW_b_m = pile{{"yellow ochre", 2.5}, {"raw umber", 1.2}, {"burnt sienna", 0.3}}
work(rect(911.1, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_b_m, coverage=3, clip=true, fill=true})
SW_b_l = pile{{"Naples yellow", 2.5}, {"lead white", 3}, {"yellow ochre", 0.6}}
work(rect(956.5, 20, 41.5, 210), {hand="body", tool="filbert 12", pile=SW_b_l, coverage=3, clip=true, fill=true})
