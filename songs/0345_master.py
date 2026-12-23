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
save(e, 345, 28)
