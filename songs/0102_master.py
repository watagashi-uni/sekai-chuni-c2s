"""幽霊東京 MASTER"""
from song import *
e = start()
# 16: both strips end in a lift and the full-width head comes a beat
# later. Both hands stay up and come down on it together.
for x in (0, 12):
    e.line(16, x, 16.25, x)
# 29 and 30: three double flicks walk to the right, then a beat of rest.
# The last pair stays up for it, each hand down on its own next key.
e.line(29.375, 12, 29.625, 12)
e.line(29.375, 5, 29.6875, 5)
e.line(30.375, 12, 30.625, 12)
e.line(30.375, 5, 30.625, 0)
save(e, 102, 28)
