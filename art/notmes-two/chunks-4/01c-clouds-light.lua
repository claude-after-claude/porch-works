dry_all{{350, 106}, {600, 72}, {912, 128}, {196, 60}}
clt = nil
for _, c in ipairs(clouds) do local m = cloud(c[1], c[2] - 4.5 * c[3], c[3]); clt = clt and (clt + m) or m end
clt = clt * cl
lay(clt, CLOUD, {w=5, length={12, 40}, at={{350, 100}, {600, 68}, {912, 124}}})
palette{scrape={SKYB, SKYM, SKYP, GNDB, GNDF, CLOUD, CLOUDS}}
