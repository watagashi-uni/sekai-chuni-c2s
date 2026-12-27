"""ミルククラウン・オン・ソーネチカ APPEND"""
from song import *
e = start()
# 0-3: the long notes that start each bar jitter over two keys in their first 12 ticks: an effect, kept
# as PJSK draws it (draft).
# 15, 47, 50-51: long notes that shake (15), swell out to the full width and back (47) or flare into a
# bell (50.25, 51.25) under the taps: effects, kept as PJSK draws them.
# 17.4375, 19.4375: a hold with a face drawn on it by short critical long notes that are never struck:
# black trails on the hold (draft).
# 27.5625-27.75: flicked pairs on alternate sides every 1/16: PJSK's own play. The draft leaves each hand
# an AIR every 1/8 (0.235 s); hands.py finds it through.
# 39.5, 57.625-58.125: two slides swing out across the field and back within a beat while the other hand
# strikes and flicks on the side they left: PJSK's own play, kept (hands.py finds it through).
# 57.375-57.6: a critical tap flung left by critical traces every 1/48, twice: one SLIDE along them
# (draft sweeps()).

# 7 and 21: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((7.75, 0, None), (7.75, 12, 8), (21.625, 5, 0), (21.625, 8, None)):
    e.line(m, x, m+0.125, y)
# 23: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(23, 11, 23.1875, 8)
# 23: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(23.25, 0, 23.375, 4)
# 23: bring both hands in from the outer flicks to the narrower chord.
e.line(23.4375, 0, 23.5625, 4)
e.line(23.4375, 12, 23.5625, 8)
# 35: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(35.5, 3, 35.625, 0)
save(e, 107, 31)
