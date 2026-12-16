"""Writes a short PJSK chart made up for this repository, as sus_to_json would give it.

  demo.py demo.json

One of each thing draft.py has a rule for: taps, a flick up off which the hand
goes on, a stair of traces, a hold whose end is a trace, a slide in a curve, the
same flick again and again over a guide.
"""
import json
import sys

BAR = 1920


class Score:
    def __init__(self, bpm=180, speeds=()):
        self.notes = []
        self.events = [{'eventType': 0, 'ticks': 0, 'changeValue': str(bpm)}, {'eventType': 3, 'ticks': 0, 'changeValue': '4/4'}]
        self.events += [{'eventType': 1, 'ticks': round(m * BAR), 'changeValue': str(v)} for m, v in speeds]

    def add(self, m, lane, width=2, base=1, category=0, crit=False, direction=0, line=0):
        """m: measures; lane: 0-11 from the left. The one written last is the last of self.notes."""
        self.notes.append({'id': len(self.notes) + 1, 'ticks': round(m * BAR), 'laneStart': lane, 'laneEnd': lane + width - 1, 'type': int(crit),
            'category': category, 'noteBaseType': base, 'direction': direction, 'noteLineType': line, 'isSkip': False,
            'previousConnectionId': -1, 'nextConnectionId': -1})
        return self.notes[-1]

    def tap(self, m, lane, width=2, **more): return self.add(m, lane, width, **more)
    def flick(self, m, lane, width=2, direction=0, **more): return self.add(m, lane, width, base=3, category=3, direction=direction, **more)
    def trace(self, m, lane, width=2, **more): return self.add(m, lane, width, base=4, category=4, **more)

    def chain(self, *points, guide=False, flick=False, crit=False):
        """A long note, or a guide: (measure, lane, width[, 1 ease out / 2 ease in])."""
        made = [self.add(p[0], p[1], p[2], base=10 if guide and i == 0 else 13 if guide and i == len(points) - 1 else 3 if flick and i == len(points) - 1 else 1,
            category=9 if guide else 3 if flick and i == len(points) - 1 else 1, crit=crit, line=p[3] if len(p) > 3 else 0) for i, p in enumerate(points)]
        for a, b in zip(made, made[1:]): a['nextConnectionId'], b['previousConnectionId'] = b['id'], a['id']

    def json(self): return {'MusicScoreEventDataList': self.events, 'NoteList': self.notes}


def demo():
    s = Score()
    for i, lane in enumerate((0, 10, 3, 7)): s.tap(i / 4, lane)
    s.tap(1, 0, 6, crit=True); s.tap(1, 6, 6, crit=True)
    s.flick(1.5, 0, 3); s.chain((1.5, 0, 3), (2, 0, 3), guide=True); s.tap(2, 0, 3)          # up, and down on the next
    for i in range(3): s.tap(1.625 + i / 8, 8 + i % 2)
    for i in range(6): s.trace(2.25 + i / 24, 10 - 2 * i)                                    # a stair of traces
    s.chain((2.5, 1, 3), (3, 1, 3)); s.trace(3, 1, 3); s.tap(2.75, 8); s.tap(3, 8)           # a hold that ends on a trace
    s.chain((3.25, 0, 3, 2), (3.75, 5, 3, 1), (4.25, 0, 3)); s.tap(3.5, 9); s.tap(4, 9)      # a slide in a curve
    s.chain((4.5, 1, 3), (4.75, 1, 3), flick=True); s.chain((4.75, 1, 3), (5.5, 1, 3), guide=True)
    for i in range(1, 7): s.add(4.75 + i / 8, 1, 3, base=11, category=8)                     # the same flick up, over a guide
    for i in range(4): s.tap(4.625 + i / 4, 8 - i % 2)
    s.flick(5.75, 0, 6, direction=1, crit=True); s.flick(5.75, 6, 6, direction=2, crit=True)
    return s.json()


if __name__ == '__main__':
    with open(sys.argv[1], 'w', encoding='utf-8') as out: json.dump(demo(), out)
