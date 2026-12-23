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
save(e, 124, 28)
