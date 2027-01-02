-- THE RIM of the bath and the deck where its taps would be: white enamel, out of an orange room. Over the iron's
-- upper edge and the foot of the water's side, both dry.
clear(); dry_all(IRON_AT); dry_all(WATER_AT); group_mixes(F.enamel)
fur(RIMM, F.enamel, F.enamel.mass, {w=5, length={14, 40}, jitter=0.06, at=RIM_AT})
fur(RIMM, F.enamel, F.enamel.fine, {w=2.2, length={8, 22}, jitter=0.06, at=RIM_AT})
fur(RIMM, F.enamel, F.enamel.fine, {w=1.4, length={5, 14}, cov=2.4, kind="round", jitter=0.06, at=RIM_AT})
