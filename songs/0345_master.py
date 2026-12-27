"""演劇 MASTER"""
from song import *
e = start()
# 20 and 26: one hand is flicked up and has nothing to play while the
# other one follows a strip for the whole bar. It stays up and comes
# down on the wide gold key as the strip ends.
e.line(20, 6, 21, 6)
e.line(26, 12, 27, 12)
# 36.5 and 38.5: the phrase ends in a double side flick and a rest.
# Both hands stay up, each lands on its own next key: 36.5 has the left
# one first, 38.5 the right one.
e.line(36.5, 3, 37, 4)
e.line(36.5, 10, 37.25, 9)
e.line(38.5, 5, 39, 5)
e.line(38.5, 12, 38.875, 9)

# 48-53 and 73: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((48.875, 13, 11), (51.5, 9, 11), (52, 11, 11), (52.5, 9, 8), (53.5, 1, 0),
                (73.75, 13, 11)):
    e.line(m, x, m+0.25, y)
# 54: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(54, 0, 54.25, 0)
# 54 and 55: alternate the flicks over the rests, starting on the left.
for m, x, y in ((54.5, 1, 3), (55.5, 11, 11)):
    e.line(m, x, m+0.25, y)
save(e, 345, 28)
