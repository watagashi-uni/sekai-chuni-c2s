"""みくみくにしてあげる♪【してやんよ】 MASTER"""
from song import *
e = start()
# 26, 42 and 50: two strips end one after the other, each
# with its own up, and nothing follows until the next bar.
# Both hands stay up and land on its first pair.
for m, x, n, y in ((26.625, 0, 27, 5), (26.75, 12, 27, 9),
                   (42.625, 11, 43, 7), (42.75, 4, 43, 0),
                   (50.625, 3, 51, 0), (50.75, 12, 51, 7)):
    e.line(m, x, n, y)

# 34 and 38: sustain the releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((34.25, 12, 9), (34.75, 0, 0), (38.25, 0, 3), (38.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 41 and 45: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x in ((41, 11), (41.375, 0), (45, 0), (45.375, 11)):
    e.line(m, x, m+0.25, x)
save(e, 124, 28)
