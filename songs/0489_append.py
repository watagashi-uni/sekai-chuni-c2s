"""熱風 APPEND"""
from song import *
e = start()
# 19, 21, 76.25: one TAP with two slides without heads going on from it (at 19 and 21 they run
# together, at 76.25 they split to both sides). Drawn as the TAP and two heads it is three notes struck
# on the same keys at once: the two slides' heads are the TAP (ExTAP where it is critical).
for m, key, ex in ((19, 1, True), (21, 13, True), (76.25, 7, False)):
    e.cut(m, key)
    for l in [l for l in e.c.longs if l.tick == e.t(m)]: l.ex = ex
# 43.5: the two crossing slides end lifting to the sides (AUL, AUR), and a critical trace flicks up
# between them, under both ends as PJSK draws them at that instant: it is the same lift. As a FLK it
# would be rubbed while letting go (the 0486 way).
e.cut(43.5, 8)
# 46.25-46.75: slides shaking their edges every 1/64: an effect, kept as PJSK draws it.
# 47-48.5: critical TAPs on heads of critical holds without their own: a CHR and a head together, as
# official charts often have. 48.75-49.5: critical TAPs whose slides curve into the held side holds
# without an end of their own: drawn on the holds (draft marks()), the TAPs stay.
# 65.5-66: the four lanes' slides change colour one by one: each shrinks to the right while a critical
# one without a head grows in from the left. The draft has a new head 0.08 s before the old slide ends,
# on keys the hand already holds: each lane is one slide, with a node where the colour changes.
for m, key, m2 in ((64.5, 1, 65.5), (64.5, 5, 65.625), (65, 9, 65.75), (65, 13, 65.875)):
    old, new = e.long(m, key), e.long(m2, key)
    t = e.t(m2)
    head = [p for p in old.points if p[0] <= t]
    head[-1] = (*head[-1][:3], True)
    old.points = head + [p for p in new.points if p[0] > t and p[2] == old.points[0][2]]
    e.c.longs.remove(new)
# 67: the four slides end on both sides and a critical trace over the whole field flicks up: both hands
# lift off them (all four ends AIR); a FLK there would be rubbed while letting go.
e.cut(67, 8)
for l in [l for l in e.c.longs if l.last == e.t(67)]: l.air = 'AIR'
# 68.5-69.75, 74.5-75.75: a critical TAP, a critical trace 1/96 on and a slide's head 1/96 after that,
# each a step further: one stroke into the slide. As a CHR and a head 0.013 s apart on shared keys it is
# two touches no hand can part: the slide starts at the TAP (ExTAP head, the 0127 way). The slides'
# ends going on into flicks out are swipes in PJSK (the traces move on): FLKs (draft).
for m, key, key2 in ((68.5, 7, 4), (68.75, 10, 5), (69, 12, 8), (74.5, 8, 12), (74.75, 5, 8), (75, 3, 5)):
    n = e.note(m, key); l = e.long(m + 4 / 384, key2)
    # The original head marks the end of the short lead-in.
    l.points.insert(0, (n.tick, n.cell, n.width, True))
    l.ex = True
    e.c.notes.remove(n)
# 70-71: slides shaking every 1/64: an effect, kept. 78-79: nearly full-width keys every 1/16 over the
# two side slides: PJSK's own (check.py's notes on long notes); each hand strikes on its slide.

# 68 and 74: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((68.5, 11, 7), (74.5, 0, 3)):
    e.line(m, x, m+0.25, y)
save(e, 489, 31)
