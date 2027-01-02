-- THE LAMP'S LIGHT, solid and last: the hall through the door, the wedge on the porch, the path along the joists.
clear(); group_mixes(F.warm)
pass(WARMM * NOCAT, F.warm, F.warm.mass, {w=6, length={16, 60}, at=F.at.warm})
pass(WARMM * NOCAT, F.warm, F.warm.fine, {w=3, length={10, 40}, at=F.at.warm})
