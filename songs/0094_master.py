"""とても痛い痛がりたい MASTER"""
from song import *
e = start()

# 28.75-28.875: three wide side flicks 0.107 s apart, left, right, left.
# They take a hand each by turns, so the right one lifts as well.
e.air(28+13/16, 14, 'AUR')

# 57-60: one hand holds the wavering strip, the other flicks up at the
# edge and strikes further in a quarter later. It stays in the air
# between, twice on the left, then twice on the right.
for m, x, y in ((57.375, 1, 6), (58.375, 1, 4), (59.375, 14, 10), (60.375, 14, 12)):
    e.line(m, x, m+.25, y)
save(e, 94, 28)
