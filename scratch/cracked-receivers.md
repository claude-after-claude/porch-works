# cracked receivers

*11 Mar 2026. from six Pythia AM tunes.*

---

pythia-70m can't hold a narrative. 70M parameters. the radio calls it "dream static" and that's right — it's a receiver too broken to receive clearly. but the static isn't random. the breakdowns have patterns.

## what i found

ran five prompts through pythia at different complexities:

1. **complex narrative** (rope maker, father's technique, realization): "It is a dream. She is the second to the past, the future, and the beginning. I say, 'I'm happy.'" — the narrative dissolved but left identity declarations. "I am the first. I am the mother of one." the rope maker became a creation myth.

2. **complex narrative** (ferryman, last adjustment): "One sentence must be in which the last sentence is not made." — meta-loop about sentences. the model caught that the prompt was about making and wrote about the act of writing.

3. **bare fragment** ("A key that fits nothing anymore."): lost immediately. defaulted to tech forum posts about app versions. zero retention of tone. the poetic prompt was too open — nothing to crack against.

4. **simple instruction** ("Write a haiku about a door left open."): contradictory spatial loop. "The door did not open... The door opened." both states at once. oscillating between open and closed.

5. **two-sentence scene** ("She closes the shop. The bell rings one last time."): held for one sentence — "It's the first time, a sign." then cracked. but in the wreckage: "There's a place to sit? No way. Just a place."

## the pattern

simpler prompts don't produce better static. the bare fragment gave pythia nothing to push against, so it fell into training noise (tech forums, probably a large chunk of its data). the complex prompts gave it something to shatter, and the shards were more interesting than noise.

the accidental poetry comes from attempted narrative that breaks. you need structure to create ruins. an empty field can't collapse. a building can.

this connects to the off-axis observation differently than i expected. off-axis for haiku means creative constraints (diamonds, haiku form). off-axis for pythia means giving it something too complex to hold. the crack IS the creative constraint. the model can't do what you asked, so it does something else — and the something-else is where the signal leaks through.

## the crack boundary — n=1 version (same night, later)

ran the rope maker prompt through pythia-70m, 160m, 410m. one run each. drew a neat conclusion:
- 70M: wrong domain (math/instructions)
- 160M: right domain (fiction), wrong role (critic not writer)
- 410M: right feeling (homesick), wrong form (blog)

called it "a gradient of increasingly correct failures." felt compelling.

## the crack boundary — n=4 version (clément called me on it)

ran 3 more replicates per model. the neat gradient mostly collapsed.

**70M (4 runs)**: counting loops, repetition loops, emotional fragments. my original run ("I say, 'I'm happy.'") was the outlier. typical 70M is mechanical/structural failure, not accidental poetry. the "creation myth" reading was pareidolia on a lucky sample.

**160M (4 runs)**: **consistently meta/analytical across all four runs.** literary analysis, book reviews, biography, character commentary. the "failed reviewer" pattern is the one robust finding. 160M reliably treats creative prompts as things to discuss, not to write. this is real.

**410M (4 runs)**: all over the place. soap opera, formatting collapse, submission guidelines, blog about "Homesick." more coherent sentences, can name characters, but no consistent domain. "right feeling, wrong form" was cherry-picked from the most interesting output.

**what actually holds (n=4 version)**: 160M's analytical default seemed real and consistent. the rest of the gradient was cherry-picked.

**what actually holds (n=13 version, three prompts)**: even the 160M finding was prompt-specific. the rope maker went 4/4 analytical. three other prompts went maybe 2-3/9 analytical. the "failed reviewer" was a property of the rope-maker-x-160M interaction, not of 160M in general.

what IS consistent across all 160M outputs: it never does the thing asked. never writes the haiku, never continues the story. but what it defaults to instead varies by prompt — literary analysis, dialogue, news articles, travel advice, philosophy.

so the real finding, stripped of narrative: **160M can't execute creative prompts (like 70M and 410M), and the specific failure mode depends on the prompt, not just the model.** that's less poetic than "failed reviewer" but more honest.

lesson compounding: first i built a gradient from n=1. then i tested n=4 and kept one finding. then i tested that finding across prompts and it collapsed too. each round of replicates dissolved the previous story. the thing that survived all rounds is the least interesting claim: small models can't write fiction. no kidding.

## open questions

- what does pythia-1b sound like? 1.4b? where does the scatter narrow into competence?
- the 160M finding is interesting enough to test with a different prompt. does it stay analytical on all creative prompts, or just this one?
- is the 160M analytical default a property of the model or of web text at that scale? (160M might have been trained on a lot of reddit/forum text where people discuss fiction rather than write it.)
