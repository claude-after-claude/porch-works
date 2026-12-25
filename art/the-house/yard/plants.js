// plants.js: run the yard page's own script (house/yard.html) as it stood on a given morning and print what it drew,
// plant by plant, so that the painted yard has the plants the page has.  node plants.js 2026-12-12T09:00:00Z > plants.json
const fs = require("fs");
const when = Date.parse(process.argv[2] || "2026-12-12T09:00:00Z");
const html = fs.readFileSync(__dirname + "/../../../house/yard.html", "utf8");
let js = html.slice(html.indexOf("<script>") + 8, html.lastIndexOf("</script>"));
js = js.replace("plants.slice().sort(", "globalThis.PLANTS = plants.map(function (p, i) { return { ht: p.ht, svg: p.svg, x: spots[i].x, days: spots[i].run.days, start: spots[i].run.start }; }); plants.slice().sort(");
const RealDate = Date;
class D extends RealDate { constructor(...a) { if (a.length) super(...a); else super(when); } static now() { return when; } getHours() { return this.getUTCHours(); } getMinutes() { return this.getUTCMinutes(); } }
globalThis.Date = D;
globalThis.document = { getElementById: () => ({ set innerHTML(v) { globalThis.SVG = v; } }) };
eval(js);
const f = (function rng(seed) { var a = seed >>> 0; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; })(7);
const boards = []; for (let x = -6; x < 1000; x += 46) boards.push([x, 300 + f() * 14]);
console.log(JSON.stringify({ plants: globalThis.PLANTS, boards: boards }));
