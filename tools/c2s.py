"""CHUNITHM c2s charts and PJSK charts in one model, for writing 中二 charts by hand.

Cells are the slider's 16 keys (float for a PJSK chart: one lane is 4/3 cells);
ticks are c2s ticks, 384 a 4/4 measure. Only the records the player reads are
kept (docs/format.md): BPM MET SFL SLP SLA TAP CHR FLK HLD HXD SLD SLC
SXD SXC AIR AUL AUR ADW ADL ADR AHD AHX ASD ASC ALD.

One thing is ours and not the game's: what nobody judges, the control points of
a SLIDE or an AIR SLIDE (SLC, ASC) and the trails (ALD), may lie between two
keys. The game's whole numbers cannot hold a curve.
"""
import json
from dataclasses import dataclass, field
from pathlib import Path

RES = 384


@dataclass
class Note:
    kind: str            # TAP CHR FLK
    tick: int
    cell: float
    width: float
    air: str = ''        # '' or AIR AUL AUR ADW ADL ADR
    flick: str = ''      # FLK: L / R;  PJSK charts: '' U L R
    trace: bool = False  # PJSK charts only
    crit: bool = False   # PJSK charts only


@dataclass
class Long:
    """HOLD / SLIDE. points: (tick, cell, width, visible); the first is the head."""
    kind: str            # HLD SLD GUIDE
    points: list
    ex: bool = False     # ExTAP head (HXD / SXD)
    air: str = ''        # AIR on its END
    head: bool = True    # PJSK: a judged head / end
    end: bool = True
    ease: list = field(default_factory=list)
    flick: str = ''
    trace_head: bool = False  # PJSK: judged by contact, no fresh press

    @property
    def tick(self): return self.points[0][0]

    @property
    def last(self): return self.points[-1][0]

    def at(self, tick):
        """(cell, width) of the path at a tick."""
        p = self.points
        for i in range(1, len(p)):
            if tick <= p[i][0] or i + 1 == len(p):
                a, b = p[i - 1], p[i]
                t = min(1, max(0, (tick - a[0]) / (b[0] - a[0]))) if b[0] > a[0] else 0
                e = self.ease[i - 1] if i - 1 < len(self.ease) else 0
                t = t * t if e == 2 else 1 - (1 - t) ** 2 if e == 1 else t
                return a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
        return p[0][1], p[0][2]


@dataclass
class Line:
    """AIR HOLD / AIR SLIDE. points: (tick, cell, width, height, action)."""
    target: str          # what it rises from: TAP CHR FLK HLD SLD (or AIR)
    points: list


@dataclass
class Crush:
    """AIR CRUSH (ALD): one straight piece. interval 0: only drawn; 38400: the
    start only; else a point to cut every `interval` ticks."""
    tick: int
    cell: float
    width: float
    height: float
    duration: int
    cell2: float
    width2: float
    height2: float
    interval: int = 0
    color: str = 'DEF'
    shape: str = 'DEF'   # how the trail faces: DEF flat, AxisY standing, AxisZ along the field, Trace a tube

    def plates(self):
        """(tick, cell, width, height) of each cut, including one exactly
        at the end. A ribbon has no cuts, even when it crosses a key."""
        if self.interval <= 0: return
        for k in ([0] if self.interval >= 38400 else range(0, self.duration + 1, self.interval)):
            f = k / self.duration if k else 0
            yield (self.tick + k, self.cell + f * (self.cell2 - self.cell),
                   self.width + f * (self.width2 - self.width), self.height + f * (self.height2 - self.height))


@dataclass
class Chart:
    bpms: list = field(default_factory=lambda: [(0, 120.0)])
    mets: list = field(default_factory=lambda: [(0, 4, 4)])   # tick, beats, unit
    sfl: list = field(default_factory=list)                   # tick, duration, speed
    notes: list = field(default_factory=list)
    longs: list = field(default_factory=list)
    lines: list = field(default_factory=list)
    crushes: list = field(default_factory=list)
    slp: list = field(default_factory=list)                   # tick, duration, speed, timeline: 0 is that of all keys
    sla: list = field(default_factory=list)                   # tick, cell, width, duration, timeline that the keys there follow
    creator: str = ''
    name: str = field(default='', compare=False, repr=False)  # file stem, not a chart record

    def seconds(self, tick):
        total, last, bpm = 0.0, 0, self.bpms[0][1]
        for t, b in self.bpms:
            if t >= tick: break
            total += (t - last) * 240 / RES / bpm
            last, bpm = t, b
        return total + (tick - last) * 240 / RES / bpm

    def heads(self):
        """Every (tick, cell, width, kind) the hands come down for."""
        out = [(n.tick, n.cell, n.width, n.kind) for n in self.notes]
        out += [(l.tick, l.points[0][1], l.points[0][2], l.kind) for l in self.longs if l.kind != 'GUIDE' and l.head]
        return sorted(out)

    def sort(self):
        self.notes.sort(key=lambda n: (n.tick, n.cell))
        self.longs.sort(key=lambda l: (l.tick, l.points[0][1]))
        self.lines.sort(key=lambda l: (l.points[0][0], l.points[0][1]))
        self.crushes.sort(key=lambda c: (c.tick, c.cell))
        return self


AIRS = ('AIR', 'AUL', 'AUR', 'ADW', 'ADL', 'ADR')


def num(text):
    """A place on the keys: a whole number, or one between."""
    v = float(text)
    return int(v) if v == int(v) else v


def fmt(v): return f'{round(v, 3):g}'


def load_c2s(path):
    chart = Chart(bpms=[], mets=[], name=Path(path).stem)
    airs, pieces, lines = [], [], []
    for raw in Path(path).read_text(encoding='utf-8-sig').split('\n'):
        p = raw.rstrip('\r\n').split('\t')
        k = p[0]
        if k == 'CREATOR': chart.creator = p[1] if len(p) > 1 else ''
        if len(p) < 4 or not p[1].lstrip('-').isdigit(): continue
        if k not in ('BPM', 'MET', 'SFL', 'SLP', 'SLA', 'TAP', 'CHR', 'FLK', 'HLD', 'HXD', 'SLD', 'SLC', 'SXD', 'SXC', 'AHD', 'AHX', 'ASD', 'ASC', 'ALD') + AIRS: continue
        t = int(p[1]) * RES + int(p[2])
        if k == 'BPM': chart.bpms.append((t, float(p[3])))
        elif k == 'MET': chart.mets.append((t, int(p[4]), int(p[3])))
        elif k == 'SFL': chart.sfl.append((t, int(p[3]), float(p[4])))
        elif k == 'SLP': chart.slp.append((t, int(p[3]), float(p[4]), int(p[5])))
        elif k == 'SLA': chart.sla.append((t, int(p[3]), int(p[4]), int(p[5]), int(p[6])))
        elif k in ('TAP', 'CHR', 'FLK'):
            chart.notes.append(Note(k, t, int(p[3]), int(p[4]), flick=p[5] if k == 'FLK' and len(p) > 5 else ''))
        elif k in ('HLD', 'HXD'):
            c, w = int(p[3]), int(p[4])
            chart.longs.append(Long('HLD', [(t, c, w, True), (t + int(p[5]), c, w, True)], ex=k == 'HXD'))
        elif k in ('SLD', 'SLC', 'SXD', 'SXC'):
            pieces.append((t, num(p[3]), num(p[4]), t + int(p[5]), num(p[6]), num(p[7]), k[2] == 'D', k[1] == 'X'))
        elif k in AIRS: airs.append((t, int(p[3]), int(p[4]), k, p[5]))
        elif k in ('AHD', 'AHX'):
            c, w = int(p[3]), int(p[4])
            lines.append((t, c, w, p[5], 5.0, t + int(p[6]), c, w, 5.0, True))
        elif k in ('ASD', 'ASC'):
            lines.append((t, num(p[3]), num(p[4]), p[5], float(p[6]), t + int(p[7]), num(p[8]), num(p[9]), float(p[10]), k == 'ASD'))
        elif k == 'ALD':
            chart.crushes.append(Crush(t, num(p[3]), num(p[4]), float(p[6]), int(p[7]), num(p[8]), num(p[9]), float(p[10]), int(p[5]), p[11] if len(p) > 11 else 'DEF', p[12] if len(p) > 12 else 'DEF'))
    for t, c, w, e, c2, w2, shown, ex in sorted(pieces, key=lambda x: x[0]):
        at = next((l for l in chart.longs if l.kind == 'SLD' and l.points[-1][:3] == (t, c, w)), None)
        if at is None:
            at = Long('SLD', [(t, c, w, True)], ex=ex)
            chart.longs.append(at)
        at.points.append((e, c2, w2, shown))
    for t, c, w, target, h, e, c2, w2, h2, action in sorted(lines, key=lambda x: x[0]):
        # A straight continuation is still the same lift. A covered
        # intermediate ACTION must not bring the whole line down.
        at = next((l for l in chart.lines if target in ('AHD', 'AHX', 'ASD', 'ASC') and l.points[-1][:4] == (t, c, w, h)), None)
        if at is None:
            at = Line(target, [(t, c, w, h, False)])
            chart.lines.append(at)
        at.points.append((e, c2, w2, h2, action))
    for t, c, w, k, target in airs:
        on = [n for n in chart.notes if (n.tick, n.cell, n.width) == (t, c, w) and not n.air]
        on += [l for l in chart.longs if l.points[-1][:3] == (t, c, w) and not l.air]
        if on: on[0].air = k
        else: chart.notes.append(Note('AIR', t, c, w, air=k))
    return chart.sort()


def save_c2s(chart, path, music=0, creator='', level=0.0, source=''):
    """Writes what load_c2s reads, in the game's record layout."""
    for x in chart.longs + chart.lines:   # the player refuses the file for one of these
        for p, q in zip(x.points, x.points[1:]):
            if q[0] <= p[0]: raise ValueError(f'a piece without a length at {p[0] / RES:.4f}: {x.points}')
        for k, p in enumerate(x.points):
            judged = isinstance(x, Long) and (p[3] or k in (0, len(x.points) - 1)) or isinstance(x, Line) and (p[4] or k == 0)
            if judged and (p[1] != int(p[1]) or p[2] != int(p[2])) or p[1] < 0 or p[1] + p[2] > 16.001: raise ValueError(f'not on the keys at {p[0] / RES:.4f}: {p}')
    for x in chart.notes + chart.crushes:
        if x.cell < 0 or x.cell + x.width > 16.001 or x.width < 1: raise ValueError(f'off the keys at {x.tick / RES:.4f}: {x}')
    at = lambda t: f'{t // RES}\t{t % RES}'
    out = ['VERSION\t1.13.00\t1.13.00', f'MUSIC\t{music}', 'SEQUENCEID\t0', 'DIFFICULT\t04', f'LEVEL\t{level:.1f}', f'CREATOR\t{creator}']
    if source: out.append(f'SOURCE\t{source}')
    base = chart.bpms[0][1]
    out += ['BPM_DEF\t' + '\t'.join([f'{base:.3f}'] * 4), f'MET_DEF\t{chart.mets[0][2]}\t{chart.mets[0][1]}', f'RESOLUTION\t{RES}', f'CLK_DEF\t{RES}', 'TUTORIAL\t0', '']
    out += [f'BPM\t{at(t)}\t{b:.3f}' for t, b in chart.bpms]
    out += [f'MET\t{at(t)}\t{u}\t{n}' for t, n, u in chart.mets]
    out += [f'SFL\t{at(t)}\t{d}\t{v:.6f}' for t, d, v in chart.sfl]
    out += [f'SLP\t{at(t)}\t{d}\t{v:.6f}\t{line}' for t, d, v, line in chart.slp]
    out += [f'SLA\t{at(t)}\t{c}\t{w}\t{d}\t{line}' for t, c, w, d, line in chart.sla] + ['']
    rows = []  # (tick, order, cell, text)
    for n in chart.notes:
        where = f'{at(n.tick)}\t{n.cell}\t{n.width}'
        if n.kind != 'AIR':
            rows.append((n.tick, 0, n.cell, f'{n.kind}\t{where}' + ('\tUP' if n.kind == 'CHR' else f'\t{n.flick or "L"}' if n.kind == 'FLK' else '')))
        if n.air: rows.append((n.tick, 2, n.cell, f'{n.air}\t{where}\t{n.kind if n.kind != "AIR" else "TAP"}\tDEF'))
    for l in chart.longs:
        t, c, w = l.points[0][:3]
        if l.kind == 'HLD': rows.append((t, 1, c, f'{"HXD" if l.ex else "HLD"}\t{at(t)}\t{c}\t{w}\t{l.last - t}' + ('\tUP' if l.ex else '')))
        else:
            for a, b in zip(l.points, l.points[1:]):
                tag = ('SX' if l.ex and a is l.points[0] else 'SL') + ('D' if b[3] else 'C')
                rows.append((a[0], 1, a[1], f'{tag}\t{at(a[0])}\t{fmt(a[1])}\t{fmt(a[2])}\t{b[0] - a[0]}\t{fmt(b[1])}\t{fmt(b[2])}\tSLD' + ('\tUP' if tag[1] == 'X' else '')))
        if l.air: rows.append((l.last, 2, l.points[-1][1], f'{l.air}\t{at(l.last)}\t{l.points[-1][1]}\t{l.points[-1][2]}\t{l.kind}\tDEF'))
    for l in chart.lines:
        flat = all(p[1:4] == (*l.points[0][1:3], 5.0) for p in l.points) and all(p[4] for p in l.points[1:])
        target = l.target
        for a, b in zip(l.points, l.points[1:]):
            if flat:
                rows.append((a[0], 3, a[1], f'AHD\t{at(a[0])}\t{a[1]}\t{a[2]}\t{target}\t{b[0] - a[0]}\tDEF'))
                target = 'AHD'
            else:
                tag = 'ASD' if b[4] else 'ASC'
                rows.append((a[0], 3, a[1], f'{tag}\t{at(a[0])}\t{fmt(a[1])}\t{fmt(a[2])}\t{target}\t{a[3]:.1f}\t{b[0] - a[0]}\t{fmt(b[1])}\t{fmt(b[2])}\t{b[3]:.1f}\tDEF'))
                target = tag
    for z in chart.crushes:
        rows.append((z.tick, 4, z.cell, f'ALD\t{at(z.tick)}\t{fmt(z.cell)}\t{fmt(z.width)}\t{z.interval}\t{z.height:.1f}\t{z.duration}\t{fmt(z.cell2)}\t{fmt(z.width2)}\t{z.height2:.1f}\t{z.color}' + ('' if z.shape == 'DEF' else f'\t{z.shape}')))
    out += [r[3] for r in sorted(rows, key=lambda r: r[:3])]
    Path(path).write_bytes(('\n'.join(out) + '\n').encode())


def speeds(events, notes=()):
    """SFL records of PJSK's speed changes; events: (tick, speed), notes: the
    ticks notes stand on, all in its ticks, 1920 a measure: five to one here.
    What has to come out right is how far along the scroll each note is. A jump
    there is a speed of 10000 for a tick, so where one falls between two of our
    ticks it is the notes rounded to them that say on which side of it they are."""
    events = [(0, 1.0)] + sorted(events)
    per = 1920 // RES
    def far(t):
        return sum((min(t, u) - a) * v for (a, v), (u, _) in zip(events, events[1:] + [(t, 0)]) if a < t)
    marks = {k: far(k * per) for t, _ in events for k in (t // per, -(-t // per))}
    stand = {}
    for t in notes:   # one inside a jump is at no place to speak of
        if not any(v > 1000 and x < t < u for (x, v), (u, _) in zip(events, events[1:])): stand.setdefault(round(t / per), []).append(t)
    for k, ts in stand.items():
        t = min(ts)   # on both sides of a jump at once: the side on which they can be seen
        if abs(far(t) - far(k * per)) > 12 * per:
            for q in (k - 1, k + 1): marks.setdefault(q, far(q * per))
            marks[k] = far(t)
    out = []
    ks = sorted(k for k in marks if k >= 0)
    for a, b in zip(ks, ks[1:]): out.append((a, b - a, round((marks[b] - marks[a]) / per / (b - a), 6)))
    end = max([ks[-1]] + [round(t / per) for t in notes]) + 2 * RES
    out.append((ks[-1], end - ks[-1], events[-1][1]))
    joined = []
    for a, d, v in out:
        if joined and joined[-1][2] == v: joined[-1] = (joined[-1][0], joined[-1][1] + d, v)
        else: joined.append((a, d, v))
    return [x for x in joined if x[2] != 1]


def load_pjsk(path):
    """sus_to_json's JSON of a PJSK chart."""
    J = json.loads(Path(path).read_text(encoding='utf-8'))
    s = lambda t: round(t * RES / 1920)
    chart = Chart(bpms=[], mets=[], name=Path(path).stem)
    for e in J['MusicScoreEventDataList']:
        if e['eventType'] == 0: chart.bpms.append((s(e['ticks']), float(e['changeValue'])))
        if e['eventType'] == 3:
            a, b = e['changeValue'].split('/')
            chart.mets.append((s(e['ticks']), int(float(a)), int(float(b))))
    chart.sfl = speeds([(e['ticks'], float(e['changeValue'])) for e in J['MusicScoreEventDataList'] if e['eventType'] == 1],
        [n['ticks'] for n in J['NoteList']])
    N = {n['id']: n for n in J['NoteList']}
    trace = lambda n: n['noteBaseType'] in (4, 8, 11) or n['category'] in (4, 6, 8)
    def flick(n):
        if n['direction'] in (1, 2): return 'LR'[n['direction'] - 1]
        return 'U' if n['noteBaseType'] in (3, 11) and n['noteBaseType'] == 3 or n['category'] in (3, 8) else ''
    pos = lambda n: ((n['laneStart']) * 4 / 3, (n['laneEnd'] - n['laneStart'] + 1) * 4 / 3)
    for n in J['NoteList']:
        if n['previousConnectionId'] != -1: continue
        c, w = pos(n)
        if n['nextConnectionId'] == -1:
            if n['noteBaseType'] in (9, 10, 12, 13): continue
            chart.notes.append(Note('TAP', s(n['ticks']), c, w, flick=flick(n), trace=trace(n), crit=bool(n['type'])))
            continue
        chain = [n]
        while chain[-1]['nextConnectionId'] in N: chain.append(N[chain[-1]['nextConnectionId']])
        guide = any(x['category'] == 9 or x['noteBaseType'] in (10, 13) for x in chain)
        path = [x for i, x in enumerate(chain) if i in (0, len(chain) - 1) or not x['isSkip']]
        L = Long('GUIDE' if guide else 'SLD', [(s(x['ticks']), *pos(x), x['noteBaseType'] == 5 or i in (0, len(path) - 1)) for i, x in enumerate(path)],
            ex=bool(n['type']), ease=[x['noteLineType'] for x in path], head=n['noteBaseType'] not in (9, 10),
            end=chain[-1]['noteBaseType'] not in (12, 13), flick=flick(chain[-1]), trace_head=trace(n))
        if not guide and len(path) == 2 and path[0]['laneStart'] == path[1]['laneStart'] and path[0]['laneEnd'] == path[1]['laneEnd']: L.kind = 'HLD'
        chart.longs.append(L)
    return chart.sort()
