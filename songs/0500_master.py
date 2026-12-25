"""余花にみとれて MASTER"""
from song import *
e = start()
e.flow()

# m12.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(12.75, 3, 12.875)
e.line(12.75, 7, 12.875, 7)
e.line(13.75, 7, 13.875, 5)
e.line(13.75, 11, 13.875)
e.line(14.75, 5, 14.875, 3)
e.line(14.75, 8, 14.875)
e.line(15.75, 5, 15.875)
e.line(15.75, 8, 15.875, 9)

# m11: the second arm is a trace on a two-key strip.
# Divide the junction between hands before they fan out.
right, left = e.long(11, 7), e.long(11.375, 7)
right.points = [(t, 8, 2, True) if t == e.t(11.375) else (t, x, w, show)
                for t, x, w, show in right.points]
left.points[0] = (e.t(11.375), 6, 2, True)
left.ex = True

# m2: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(2, 5).ex = True
e.long(3, 5).ex = True
e.long(4, 5).ex = True
save(e, 500, 25)
