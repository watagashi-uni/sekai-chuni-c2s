"""Build an offline playtest list from C2S changes and the player's F8 marks."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess

from settings import CHARTS, NAME, ROOT, digest

BAR = 384
DURATION = {'HLD': 5, 'HXD': 5, 'SLD': 5, 'SLC': 5, 'SXD': 5, 'SXC': 5,
            'AHD': 6, 'AHX': 6, 'ASD': 7, 'ASC': 7, 'ALD': 7, 'SFL': 3, 'SLP': 3, 'SLA': 5}
TAGS = set(DURATION) | set('BPM MET TAP CHR FLK AIR AUL AUR ADW ADL ADR'.split())
TIMING = {'BPM', 'MET', 'SFL', 'SLP', 'SLA'}
HEADER = re.compile(r'\[(\d{4,}) (\S+) .*\] (\S+)(?: ([0-9a-f]{16}))?(.*)$')
MARK = re.compile(r'M(\d+(?:\.\d+)?) (\S+) (暂停|边打边按)(.*)$')


def records(raw):
    """Count duplicates, ignore record order, never put raw records in a report."""
    rows = Counter()
    for line in raw.decode('utf-8-sig').splitlines():
        fields = tuple(line.split())
        if not fields:
            continue
        if fields[0] == 'RESOLUTION' and int(fields[1]) != BAR:
            raise ValueError('Only charts with resolution 384 are supported')
        if fields[0] in TAGS:
            rows[fields] += 1
    return rows


def marks(text):
    grouped, current, ignored = defaultdict(list), None, 0
    for line in text.splitlines():
        line = line.strip()
        if line.startswith('['):
            header = HEADER.fullmatch(line)
            current = None
            if header and header[3] == '专写谱':
                name = header[1] + '_' + header[2].lower()
                if NAME.fullmatch(name):
                    current = name, header[4], '镜像' in header[5]
        elif line.startswith('M'):
            point = MARK.fullmatch(line)
            if not current or not point or len(point[1]) > 14:
                ignored += 1
                continue
            name, version, mirror = current
            grouped[name].append(dict(at=float(point[1]), seconds=point[2], live=point[3] == '边打边按',
                                      text=point[4].strip()[:500], version=version, mirror=mirror))
    return grouped, ignored


def changed_ranges(old, new):
    a, b = records(old), records(new)
    changes = []
    for sign, counts in [('-', a-b), ('+', b-a)]:
        for row, count in counts.items():
            kind = row[0]
            start = int(row[1])*BAR + int(row[2])
            end = start + (max(0, int(row[DURATION[kind]])) if kind in DURATION else 0)
            changes.append((start//BAR, end//BAR, sign+kind, count))
    grouped = []
    for start, end, tag, count in sorted(changes):
        if not grouped or start > grouped[-1]['end'] + 1:
            grouped.append(dict(start=start, end=end, tags=Counter()))
        last = grouped[-1]
        last['end'] = max(last['end'], end)
        last['tags'][tag] += count
    return grouped


def describe(name, old, new, notes):
    before, after = (digest(x) if x is not None else '' for x in (old, new))
    items = []
    if old is None or new is None:
        kind = '未找到谱面' if old is new else '整谱新增' if new is not None else '确认下架'
        items.append(dict(kind=kind, marks=[]))
    elif old != new:
        items = [dict(**r, kind='改谱', marks=[]) for r in changed_ranges(old, new)]
        if not items:
            items.append(dict(kind='仅格式或头信息', marks=[]))
    for note in notes:
        version = note['version']
        origin = ('当前版' if version and version == after else '基准版' if version and version == before
                  else '版本不符' if version else '版本未知')
        at = note['at']
        earlier, later = (1.5, .25) if note['live'] else (.5, .5)
        item = None
        if origin in ('当前版', '基准版'):
            item = next((r for r in items if r['kind'] == '改谱' and
                         r['start'] <= at+later and at-earlier < r['end']+1), None)
        if item is None:
            item = dict(kind='核对版本' if origin.startswith('版本') else '标记复测',
                        start=int(at), end=int(at), marks=[])
            items.append(item)
        item['marks'].append(dict(**note, source=origin))
    for item in items:
        item.update(name=name, before=before, after=after)
        item['id'] = digest(json.dumps(item, sort_keys=True).encode())
    return items


def prioritize(tasks):
    """Choose a deterministic first round without changing identity or judgement."""
    def signature(task):
        return tuple(sorted(task['tags']))

    changes = [t for t in tasks if t['kind'] == '改谱']
    frequency = Counter(map(signature, changes))
    # Never sample timing changes. Keep short batches whole.
    eligible = [key for key, n in frequency.items()
                if n >= 3 and not any(t[1:] in TIMING for t in key)]
    common = set(sorted(eligible, key=lambda k: (-frequency[k], k))[:3])
    groups = defaultdict(list)
    for task in tasks:
        task['group'] = ''
        if task['kind'] != '改谱':
            task['firstPass'] = task['kind']
            continue
        key = signature(task)
        task['firstPass'] = '标记优先' if task['marks'] else ''
        if key not in common:
            timing = any(t[1:] in TIMING for t in key)
            task['firstPass'] = task['firstPass'] or ('变速或拍号' if timing else '少见组合')
            continue
        width = task['end'] - task['start'] + 1
        span = 1 if width == 1 else 2 if width < 4 else 4
        groups[key, task['name'].split('_')[1], span].append(task)

    for i, key in enumerate(sorted(groups), start=1):
        rows = sorted(groups[key], key=lambda t: (sum(t['tags'].values()), t['name'], t['start']))
        for t in rows:
            t['group'] = f'G{i:02d}'
        typical, largest = rows[(len(rows)-1)//2], rows[-1]
        largest['firstPass'] = largest['firstPass'] or '改动最多'
        typical['firstPass'] = typical['firstPass'] or '居中样本'


def git(*args):
    return subprocess.check_output(['git', '-C', ROOT, *args])


def report(base, text='', only=()):
    commit = git('rev-parse', '--verify', '--end-of-options', base+'^{commit}').decode().strip()
    baseline = {}
    for raw in git('ls-tree', '-r', commit, '--', 'charts/').decode().splitlines():
        info, path = raw.split('\t', 1)
        if path.endswith('.c2s') and NAME.fullmatch(Path(path).stem):
            baseline[Path(path).stem] = info.split()[2]
    current = {p.stem:p for p in CHARTS.glob('*.c2s') if NAME.fullmatch(p.stem) and not p.is_symlink()}
    grouped, skipped = marks(text)
    names = set(baseline) | set(current) | set(grouped)
    if only:
        unknown = set(only)-names
        if unknown:
            raise ValueError('Unknown chart: ' + ', '.join(sorted(unknown)))
        names.intersection_update(only)
    changed = {Path(p).stem for p in git('diff','--no-ext-diff','--no-renames','--name-only',commit,'--','charts/').decode().splitlines()}
    tasks = []
    for name in sorted(names & (changed | set(grouped) | (set(current)^set(baseline)))):
        new = current[name].read_bytes() if name in current else None
        old = git('cat-file', 'blob', baseline[name]) if name in baseline else None
        tasks.extend(describe(name, old, new, grouped[name]))
    unique = {r['id']:r for r in tasks}
    ordered = sorted(unique.values(), key=lambda r:(not r['marks'], r['kind']!='核对版本', r['name'], r.get('start',-1)))
    prioritize(ordered)
    return dict(base=commit[:10], skipped=skipped, tasks=ordered)


def html(data):
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    return Path(__file__).with_name('retest.html').read_text(encoding='utf-8').replace('@@DATA@@', payload)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', default='HEAD')
    parser.add_argument('--marks', type=Path)
    parser.add_argument('--only', nargs='+', default=[])
    parser.add_argument('--out', type=Path, default=ROOT/'.cache'/'retest.html')
    args = parser.parse_args()
    if args.out.suffix.lower() != '.html':
        parser.error('Use an .html output file')
    data = report(args.base, args.marks.read_text(encoding='utf-8-sig') if args.marks else '', args.only)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html(data),encoding='utf-8')
    first = sum(bool(t['firstPass']) for t in data['tasks'])
    print(f"{first} first pass / {len(data['tasks'])} checks, {data['skipped']} ignored marks → {args.out}")
