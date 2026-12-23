"""Just Be Friends MASTER"""
from song import *
e = start()
# 2: the long shaking strips of the intro open to both sides
# and lift. Nothing else sounds before the verse starts on 3,
# so both hands stay up for the beat and drop on it together.
for x, y in ((0, 0), (9, 12)):
    e.line(2.75, x, 3, y)

# 43 and 51: two parallel curves are thrown right, later left,
# and the same beat of rest follows. Both hands go up and come
# down side by side on the next pair.
for m, x, y in ((43.25, 4, 5), (43.25, 11, 12), (51.25, 0, 0), (51.25, 7, 7)):
    e.line(m, x, m+.25, y)
save(e, 27, 28)
