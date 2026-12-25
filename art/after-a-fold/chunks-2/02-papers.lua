-- THE PAPERS. The stack is under my hand and forearm, not over there; its top sheet is the largest light after the
-- window and a step under it. The one sheet I read lies askew beyond my hand. The letter is at the far edge, half out
-- of its envelope, as it was. Slips where things stood: pale, quiet, a step off the table and nothing under them.
palette{scrape={WALL_DK, GLASS_C, GLASS_W, REVEAL, SILLP, BARP, TABLE_S}}
local n = 0
while (drying(300, 800) ~= "dry" or drying(700, 650) ~= "dry" or drying(200, 1150) ~= "dry") and n < 300 do wait(2 * 24 * 60); n = n + 2 end
PAPER = pile{{"lead white", 10}, {"raw umber", 0.16}, {"yellow ochre", 0.03}, {"bone black", 0.02}, name="the top sheet"}        -- a step under 220,216,217
EDGE = pile{{"lead white", 8}, {"bone black", 0.5}, {"raw umber", 0.3}, name="the stack's side"}                                 -- 148,146,149
NOTEP = pile{{"lead white", 10}, {"cobalt blue", 0.02}, {"bone black", 0.03}, name="the note"}                                    -- 206,210,218
ENV = pile{{"raw umber", 1.5}, {"burnt sienna", 0.8}, {"yellow ochre", 0.6}, {"lead white", 2.2}, name="envelope"}                -- 180,139,107
LETP = pile{{"lead white", 10}, {"raw umber", 0.25}, {"yellow ochre", 0.12}, name="the letter"}                                   -- 225,209,193
SLIP = pile{{"lead white", 10}, {"raw umber", 0.4}, {"yellow ochre", 0.2}, name="a slip"}                                         -- 220,201,181
SH_TABLE = pile{{"lead white", 4.4}, {"raw umber", 1.5}, {"bone black", 0.5}, {"yellow ochre", 0.25}, name="shadow on the table"}
function quad(at, u0, v0, u1, v1, h) return poly{at(u0, v0, h), at(u1, v0, h), at(u1, v1, h), at(u0, v1, h)} end
function lay(m, p, ang)
  for pass = 1, 2 do
    work(m, {hand="body", tool={kind="filbert", width=12, lay=2.2}, pile=p, coverage=2.8, clip=true, angle=ang or 0, length={60, 160}, mix_jitter=0.015, fill=true})
    if pass == 1 then local k = 0; while drying(DRYAT[1], DRYAT[2]) ~= "dry" and k < 200 do wait(2 * 24 * 60); k = k + 2 end end
  end
end
-- the stack throws a narrow shadow toward me on the table; then its near side, then the top sheet
stack_sh = poly{PAGE(-0.105, -0.148, 0), PAGE(0.105, -0.148, 0), PAGE(0.111, -0.176, 0), PAGE(-0.099, -0.176, 0)} * NH
work(stack_sh, {hand="body", tool="filbert 8", pile=SH_TABLE, coverage=2.4, clip=true, angle=0, fill=true})
blend(stack_sh:grow(5) * NH * rect(0, Y(0.177 - 0.03) - 14, 1000, 40), {angle=0})
stack_side = poly{PAGE(-0.105, -0.148, 0), PAGE(0.105, -0.148, 0), PAGE(0.105, -0.148, STACK_H), PAGE(-0.105, -0.148, STACK_H)} * NH
work(stack_side, {hand="body", tool="filbert 8", pile=EDGE, coverage=2.8, clip=true, angle=0, fill=true})
sheetm = quad(PAGE, -0.105, -0.148, 0.105, 0.148, STACK_H)
DRYAT = PAGE(-0.05, 0.0, STACK_H); lay(sheetm * NH, PAPER, 0)
-- the sheets in the stack's side: a few lines, lost toward the right
local n2 = 0; while drying(PAGE(-0.05, -0.148, 0.01)[1], PAGE(-0.05, -0.148, 0.01)[2]) ~= "dry" and n2 < 100 do wait(24 * 60); n2 = n2 + 1 end
LINEP = pile{{"lead white", 5}, {"bone black", 0.8}, {"raw umber", 0.3}, medium=0.2, name="between sheets"}
local rg = brush{kind="rigger", width=1.6, point=1}
for i, h in ipairs{0.004, 0.008, 0.0115, 0.0155} do
  for _, sgm in ipairs{{-0.105, -0.05}, {-0.05, 0.0}, {0.0, 0.04 + 0.01 * i}} do
    rg:reload(LINEP, 0.4); rg:stroke({PAGE(sgm[1], -0.148, h), PAGE(sgm[2], -0.148, h)}, {pressure=0.25, clip=stack_side})
  end
end
-- the note, lying partly on the stack's far corner: its shadow first, a thin step toward me, then the sheet
notem = quad(NOTE, -0.065, -0.09, 0.065, 0.09, 0.012)
note_sh = quad(NOTE, -0.063, -0.097, 0.067, 0.083, 0.004) - notem
work(note_sh * NH * (-sheetm), {hand="body", tool="filbert 5", pile=SH_TABLE, coverage=2.2, clip=true, angle=0, fill=true})
work(note_sh * NH * sheetm, {hand="body", tool="filbert 5", pile=EDGE, coverage=2.2, clip=true, angle=0, fill=true})
DRYAT = NOTE(0.03, 0.03, 0.012); lay(notem * NH, NOTEP, math.rad(-16))
-- the letter, then its envelope over it
letm = quad(LETTER, -0.185, -0.043, -0.02, 0.043, 0.003)
envm = quad(LETTER, -0.085, -0.055, 0.135, 0.055, 0.004)
DRYAT = LETTER(-0.14, 0, 0.003); lay(letm - envm, LETP, 0)
DRYAT = LETTER(0.05, 0, 0.004); lay(envm, ENV, 0)
ENV_D = pile{{"raw umber", 2}, {"burnt sienna", 0.7}, {"bone black", 0.4}, {"lead white", 1}, name="inside the envelope"}
work(quad(LETTER, -0.085, -0.043, -0.068, 0.043, 0.004), {hand="body", tool="filbert 4", pile=ENV_D, coverage=2.2, clip=true, angle=math.pi / 2, fill=true})
-- three slips where things stood
SLIPS = {sheet_at(-0.235, 0.455, 8), sheet_at(0.27, 0.43, -32), sheet_at(-0.02, 0.655, -6)}
for i, s in ipairs(SLIPS) do
  DRYAT = s(0, 0, 0.001); lay(quad(s, -0.03, -0.012, 0.03, 0.012, 0.001) * NH, SLIP, 0)
end
