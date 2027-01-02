-- WHISKERS, each one stroke of a small brush pressed lightly, over the bare paper.
clear(); dry_all(FUR_AT)
local wd = mix("whd")
local W = {
  {{742, 531}, {800, 512}, {872, 500}}, {{745, 536}, {815, 530}, {900, 535}}, {{746, 541}, {812, 548}, {888, 566}},
  {{744, 546}, {800, 566}, {862, 600}}, {{741, 551}, {790, 586}, {836, 634}}, {{741, 527}, {790, 498}, {840, 476}},
  {{737, 523}, {770, 486}, {800, 452}}, {{596, 372}, {634, 344}, {684, 326}}, {{602, 378}, {650, 360}, {704, 352}}}
local br = brush{kind="round", width=1.2}; local pr = br:pressure_for(1.2)
for _, w in ipairs(W) do
  br:reload(wd, 0.45)
  br:gesture({{w[1][1], w[1][2], pr * 0.6}, {w[2][1], w[2][2], pr * 0.42}, {w[3][1], w[3][2], pr * 0.1}}, {wobble=0.08})
end
