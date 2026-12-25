-- the table a second time, on dry paint, so no ground shows through the light
dry_all({{200, 700}, {300, 1150}, {800, 800}, {150, 950}})
lay_table()
-- the far edge of the table against the wall: found, but not ruled
blend(rect(0, FAR - 3, 1000, 6), {angle=0})
