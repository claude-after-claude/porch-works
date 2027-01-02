-- trials: how wide and how wet a single loaded stroke is, for the post, a rail and a leg
local dark = pile{{"bone black", 2}, {"raw umber", 1.5}, {"ultramarine blue", 0.4}, medium=0.3}
local big = brush("flat", 42)
big:load(dark, 1.0)
big:gesture({{200, 100, 0.9}, {206, 400, 0.85}, {198, 700, 0.9}}, {wobble=6})
local mid = brush("flat", 24)
mid:load(dark, 1.0)
mid:gesture({{300, 300, 0.8}, {500, 284, 0.9}, {700, 300, 0.8}}, {wobble=4})
local thin = brush{kind="round", width=14, point=0.6}
thin:load(dark, 1.0)
thin:gesture({{400, 400, 0.9}, {392, 520, 0.7}, {384, 640, 0.3}}, {wobble=3})
thin:load(dark, 1.0)
thin:gesture({{500, 400, 0.6}, {503, 440, 0.6}}, {wobble=2})
print(big:mark_width(0.9), mid:mark_width(0.85), thin:mark_width(0.8), big:fullness())
