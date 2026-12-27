"""at APPEND"""
from song import *
e = start()
# 4.90625-5: the four critical hits roll into four unheaded strips.
# Keep each finger down from its own hit, showing the three traces
# as steps at the speed jump. The outer strips already start on time.
for i in range(4):
    m, x = 5 - (3-i)/32, 4*i
    e.cut(m, x)
    arm = e.long(m if i == 0 else 5, x)
    if i in (1, 2): arm.points.insert(0, (e.t(m), x, 4, True))
    arm.ex = True

# 5-9: a glitch out of 58 guides and slides of one lane that jump about, none of them judged, over the
# four slides that are played; 52: pieces of a frame that opens at the edges. Kept as drawn; the
# judged-nowhere slides that would have heads to strike are drawn too.
for m, key in ((7.5026, 14), (7.6406, 2), (7.875, 11), (8, 5), (8.15625, 14)):
    l = e.long(m, key); e.c.longs.remove(l)
    e.draw(*((t / 384 + e.off, c + w / 2) for t, c, w, *_ in l.points), color="BLK")
# A critical trace that only marks the end of a long note: PJSK gives it to the hand that is there. An
# ExTAP would have to be struck on the keys that are still held.
for m, *keys in ((9, 1, 4, 6, 12), (14.6875, 14), (16.125, 3), (19.125, 14), (21.125, 14), (21.625, 1), (26.5, 1, 14), (33, 1), (33.6875, 1), (34.5, 14),
                 (35.375, 1, 14), (45.75, 14), (57.3125, 2), (58.875, 3), (85.25, 14), (102.5, 8)):
    for key in keys: e.cut(m, key)
# m20/52: the chords supply the unjudged heads. Several
# strips converge on a single directed trace. Lift once off
# the common tip and leave no separate flick there.
for m, keys in ((20.375, [1, 7, 11]), (52.25, [0, 4, 8, 12])):
    for x in keys:
        n = e.note(m, x)
        e.long(m, x).ex = n.kind == 'CHR'
        e.c.notes.remove(n)
for m, key, air in ((20.625, 9, 'AUR'), (52.75, 7, 'AIR')):
    e.cut(m, key)
    e.long(m, key, end=True, slack=0).air = air
# 35.75: four keys, and four traces on them 0.07 s later, where what hangs on them ends: one hit
for key in (1, 5, 10, 14): e.cut(35.7995, key)
# 19, 34.75: slides that shake every tick: an effect, kept.
# At 34.75 the two edge taps already start those strips. The previous
# strip covers only the centre trace. Show the three separate spans
# until the first shake instead of duplicating both attacks.
for x in (0, 12):
    e.cut(34.75, x)
    l = e.long(34.75, x)
    l.points[:1] = [(l.tick, x, 4, True), (l.tick + 2, *l.points[0][1:3], False)]
# 44.69: transfer at the full-width flash, then follow the right
# edge. Keep the flash as a step without an extra lift and head.
e.long(44.6875, 2, end=True).air = ''
# 85, 86: a key across the two slides that one hand holds, for the other hand: two keys of it clear of them
e.place(85, 11, 5, 10); e.place(86, 5, 1, 11)

# 21: the taps at the ends of the wide grips lead inwards.
# Mirror the second stroke, retaining the independent releases.
e.flow(21.125, 21.6875)

# 33-34: the two fingers on one side lift together over the
# other slide. Only the inner finger lands on the returning hit.
e.line(33.375, 8, 33.6875, 8)
e.line(33.375, 12, 33.6875)
e.line(34.125, 0, 34.5)
e.line(34.125, 4, 34.5, 7)
# 40: hold the right up over the left hand's full sweep.
# Return on the gold hit as the left releases outwards.
e.line(40.125, 8, 40.5, 9)
save(e, 813, 36)
