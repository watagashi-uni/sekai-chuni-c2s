"""ミラクルペイント MASTER"""
from song import *

e = start()
# m51 and 86: the two ups a twelfth apart use opposite hands.
# The first lift sits on the inside key at m51, outside at m86.
e.air(51+2/3, 7, 'AIR')
e.air(86+2/3, 12, 'AIR')
# m84: pick up the left swipe against the opening right tap.
# The other hand takes the next swipe back through the centre.
e.air(84+1/24, 7, 'AUL')

# 49, 51 and 88: alternate the flicks over the rests, starting on the
# left.
for m, x, y in ((49.75, 0, 4), (51.75, 11, 12), (88.75, 5, 7)):
    e.line(m, x, m+0.25, y)
# 95: alternate the slide releases over the rests, starting on the
# left.
for m, x in ((95.25, 0), (95.75, 12)):
    e.line(m, x, m+0.25, x)
# 98, 99 and 100: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((98+11/12, 8, 8), (99+5/12, 4, 4), (99+11/12, 8, 12), (100+5/12, 4, 0)):
    e.line(m, x, m+0.25, y)
# 118: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(118.75, 12, 119, 12)
save(e, 36, 30)
