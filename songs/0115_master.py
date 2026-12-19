"""アンノウン・マザーグース MASTER"""
from song import *
from draft import glide_points

e = start()
# m8: six short strokes move left in pairs. Use one common
# boundary for the two strips, with the faster steps in the
# middle. Show the relays on the alternating original heads.
for i, key in enumerate((12, 7, 9, 4, 7, 1)):
    e.drop(8 + i/12, key)
edge = glide_points([(e.t(8 + i/12), x) for i, x in
                     enumerate((12, 11, 10, 8, 6, 5, 4))], 4, set())
for side in (0, 1):
    ticks = [e.t(8 + i/12) for i in (side, side+2, side+4, side+5)]
    points = [(t, x - 4*side, w, t in ticks) for t, x, w, _ in edge
              if ticks[0] <= t <= ticks[-1]]
    e.c.longs.append(Long('SLD', points, air='AUL' if side else ''))

# m48: four right-hand ups over the left-hand taps. No need
# to lose the entire run: lift on two and four (360 ms apart).
e.air(48+1/6, 12, 'AIR')
# m95-96: both hands release together for a full eighth rest
# before the next accent. Keep the three distinct attacks.
save(e, 115, 30)
