"""みくみくにしてあげる♪【してやんよ】 APPEND"""
from song import *
e = start()
def flicks(m, *keys_dirs):
    """The FLKs at m over these keys point this way: the way the hand moves (the draft's follow the side of the field)."""
    for key, d in keys_dirs: e.note(m, key, ('FLK',)).flick = d
def unflick(m, key):
    """Takes away the FLK at m over key (there is a TAP under it)."""
    e.c.notes.remove(e.note(m, key, ('FLK',)))
# 6.5, 7: the wandering slide passes the middle under a wide tap and the hands swap sides on it: the tap
# on the slide is PJSK's (check.py's note on a long note).
# 13.125-13.375: a tap on a slide without a head that holds the middle and parts into a V: the tap is
# the slide's head, not a TAP struck on it again. The other arm of the V starts on the held keys at
# 13.25 (headless in PJSK): ExTAP.
e.cut(13.125, 7)
e.long(13.25, 7).ex = True
# 14.875, 15.375: a tap (a slide's end) swept over two traces 1/64 apart into the next slide's head; the
# last trace covers the head's keys 0.023 s before it: ExTAP (guard() lets it be).
for m, key in ((14.9219, 1), (15.4219, 13)): e.long(m, key).ex = True
# 22.625, 22.875: a tap with a guide carrying the hand over two traces 1/16 apart (a swipe, FLKs);
# the first FLK of each points by the side of the field, not the way the guide goes.
flicks(22.6875, (7, 'L'))
flicks(22.9375, (4, 'R'))
# 25.25-25.625, 29.25-29.625: three taps each swept over two traces 1/64 apart, all three the same way:
# the FLKs on the other half pointed the other way.
flicks(25.2656, (12, 'L')); flicks(25.2812, (10, 'L'))
flicks(25.6406, (2, 'R')); flicks(25.6562, (4, 'R'))
flicks(29.2656, (2, 'R')); flicks(29.2812, (4, 'R'))
flicks(29.6406, (12, 'L')); flicks(29.6562, (10, 'L'))
# 32.375-35: a slide ends flicking to the side as the other hand starts the next on the keys it swept
# through: ExTAP heads (draft).
# 41-42.25, 45-46.25: PJSK strikes a tap (a hold with no length) with a trace flicked up on it: a tap
# flicked up, TAP and AIR (41, 45: the trace is critical, an ExTAP). The draft keeps the trace as a FLK
# one key wide beside the tap (check.py: FLK over TAP). In between, the taps are swept over traces
# 1/64 apart, each group all one way, and at 42.125 / 46.125 both hands swipe in from the held edges:
# the FLKs pointing the other way are turned.
for b in (41, 45):
    unflick(b, 4); n = e.note(b, 8); n.kind, n.air = 'CHR', 'AIR'
    for key in (0, 8): unflick(b + .375, key); e.note(b + .375, key + 2).air = 'AIR'
    for key in (0, 4, 8, 12): unflick(b + 1.25, key); e.note(b + 1.25, key + 2).air = 'AIR'
    flicks(b + .2656, (4, 'R'))
    flicks(b + .6406, (10, 'L'))
    flicks(b + 1.1354, (3, 'R'), (12, 'L'))
    flicks(b + 1.1458, (4, 'R'), (10, 'L'))
# 42.5-42.75, 46.5-46.75: four holds over the whole width under traces: nodes; their ends lift (draft).
# 43-44.4, 51-52.4: taps swept over a trace 1/64 apart into a hold, and both hands swept in from the
# edges into the middle one: FLKs the way the hands go, and the holds they slide into are ExTAPs.
for m, key in ((43.0312, 13), (43.2812, 1), (43.4062, 7), (44.0312, 1), (44.1562, 13), (44.4062, 7), (51.0312, 7), (52.0312, 7)):
    e.long(m, key).ex = True
for m in (43.3906, 44.3906, 51.0156): flicks(m, (4, 'R'), (10, 'L'))
flicks(52.0156, (10, 'L'))
flicks(52.1406, (4, 'R'))
# 49-49.75: slides with holes spelling ミ and 7: joined and drawn as PJSK has them (draft).
# 56.375-57: slides drawn as quavers (♪ ♫): kept, each a slide as PJSK judges it.

# 10, 27 and 28: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((10.375, 11), (27, 0), (27.375, 11), (28.125, 0)):
    e.line(m, x, m+0.25, x)
# 11: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(11.875, 0, 12.125, 0)
# 18: carry the paired flicks over the gap to the two new heads.
e.line(18.75, 0, 19, 0)
e.line(18.75, 8, 19, 8)
# 21 and 22: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((21.125, 11), (21.375, 3), (21.625, 11), (22.125, 0), (22.375, 8)):
    e.line(m, x, m+0.25, x)
save(e, 124, 29)
