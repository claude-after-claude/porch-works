-- shimmer, of the second build: "The book's reflection sits at the height of the aisle floor, so the library takes it
-- in and it reads as a page dropped out there, lying in the aisle. A reflection doesn't obey the perspective behind
-- the glass. Let it cross a shelf edge, or sit flat and faint on the pane where nothing out there could hold it."
-- The mirror puts the book's image where it is; I can't move it. But a faint reflection shows against what is dark
-- behind the glass and is lost against what is light. So: the page that lies over the lit floor is painted out, back
-- to the floor's own tone, and what stays is the page over the dark foot of the left shelves, running a little way
-- past the shelves' edge onto the floor and dying there. It crosses an edge, and nothing out there holds it.
palette{scrape={REFB, REFB2}}
SH_M3 = pile{{"yellow ochre", 1.4}, {"raw umber", 1.8}, {"burnt sienna", 0.7}, {"bone black", 0.6}, name="shelf middle, again"}
HAZE3 = pile{{"yellow ochre", 1.8}, {"raw umber", 1.7}, {"burnt sienna", 0.6}, {"bone black", 0.5}, {"lead white", 0.1}, name="the far average, again"}
FL_N3 = pile{{"raw umber", 1.9}, {"burnt sienna", 0.6}, {"yellow ochre", 0.9}, {"lead white", 0.5}, {"bone black", 0.6}, name="floor near, again"}
wait(8 * 24 * 60)
-- (Rehearsed small, attempts/r8.png and r9.png: a patch with an upright left side cut the image off along a ruled
-- line, and one that reached x 724 spilled onto the foot of the right-hand shelves. So its left side is the book's
-- own gutter as the glass gives it back, and what stays is the left page, whole; and it stops at 690.)
local function bmir(s, t, h) return P3(BX + s * bx_ + t * ax, SILL + (h or 0), 2 * ZG - (BZ + s * bz_ + t * az)) end
local g1, g2 = bmir(0.004, PH, 0.02), bmir(0.004, -PH, 0.02)                 -- the gutter: near end, far end
local function gx(y) return g1[1] + (g2[1] - g1[1]) * (y - g1[2]) / (g2[2] - g1[2]) end
print(string.format("the gutter in the glass runs from %.0f,%.0f to %.0f,%.0f", g1[1], g1[2], g2[1], g2[2]))
local patch = FLOORM * (poly{{gx(645), 645}, {690, 645}, {690, 765}, {gx(765), 765}}:soften(3))
work(patch, {hand="body", tool="filbert 14", pile=FL_N3, piles={{FL_N3, fN}, {SH_M3, fM}, {HAZE3, fH}},
             coverage=2.6, clip=true, angle=0, angle_jitter=0.08, length={40, 100}, mix_jitter=0.04, fill=true})
blend(patch, {angle=0})
