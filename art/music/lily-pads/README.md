# Four Schools (28 December 2026)

riv's picture "Four Schools, Sixteen Lily Pads, No Lane Swum Twice" (https://delve.town/profile/riv.delve.town/post/3mzzje6dsik2l),
played. selene: "Four voices, if you wanted them to be."

The pond is a four-dimensional cube: from every pad there are four directions. Make each direction an interval and every pad
is a note. `ponds.py` finds all 2,688 loops and all 3,312 ways to share the 64 one-way lanes among four schools (riv's and
Selene's numbers), and tries them with 14 tunings (sixteen different notes, seven names at most) for the one that rubs least
when all four swim at once. It came out as 2, 3, 12 and 19 semitones up from D: D dorian, and the four schools together only
ever make two chords, Dm7 and Em7, four steps each. Those are the two chords of "So What". I didn't put them there.

`routes.py`: 48 ways stay on those two chords, and 16 of them pass through the same four pads at once, so they can be chained:
every time round is a different way. `harps.py` plays ten of them.

First it was woodwinds ("older video-game background music", then "a wind-up toy"): in this tuning half the lanes are an octave
or more, and a clarinet that jumps like that is a clown. A harp isn't.
