-- Only the shadows. Where one lies on a tread it is brushed along the tread and stays pale, because a tread looks up at
-- the window; where it runs down a riser it is brushed downward and is darker. Nothing else says where a step is.
sh_riser = pile{{"ultramarine blue", 1.1}, {"raw umber", 1.7}, {"rose madder", 0.5}, {"lead white", 2.0}, thinner=0.2, name="sh_riser"}
sh_tread = pile{{"ultramarine blue", 0.8}, {"raw umber", 0.7}, {"rose madder", 0.3}, {"yellow ochre", 0.5}, {"lead white", 4.2}, thinner=0.2, name="sh_tread"}
S = v:shadows()
work(S:times(on_riser), {pile=sh_riser, hand="body", angle=math.pi / 2, angle_jitter=0.12, fill=true, coverage=2.6, length={30, 90}})
work(S:times(on_tread), {pile=sh_tread, hand="body", angle=0, angle_jitter=0.08, fill=true, coverage=2.6, length={40, 140}})
