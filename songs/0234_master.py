"""徳川カップヌードル禁止令 MASTER"""
from song import *
e = start()
# m20. The question marks are cut out between playable
# strips. Keep both. At m27-28 and 63-64 the letter strokes
# are also the actual holds. Keep every step and change of
# width, including the accelerating shakes in m32-35 and 62.

# m65.125. The gold left flicks grow from half width to
# full. Alternate hands from right to left, with 337 ms
# between lifts of the same hand. The release at 65 is left.
# m66. All thirteen sixteenths are genuine leftward hits.
# Both hands need to alternate on the ground at 84 ms per
# hit. Lift only on the last, with no plates on side flicks.
for i in range(1, 8):
    e.air(65+i/8, 10, 'AUL')

# m90.5. Right-left-right would repeat right in 169 ms.
# Leave the first hit down and lift on the closing two.
save(e, 234, 31)
