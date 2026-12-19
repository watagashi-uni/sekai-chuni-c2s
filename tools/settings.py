"""Where things are, and what local.json (not committed; local.example.json) says."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHARTS = ROOT / 'charts'             # what build.py writes; not committed
SONGS = ROOT / 'songs'
PICTURES = ROOT / 'docs/charts'      # each chart as a picture, and versions.json: of which version
SCORES = ROOT / '.cache/scores'      # PJSK's charts, .sus and .json; not committed
VERSIONS = ROOT / '.cache/versions'  # every chart build.py ever wrote here, by its hash
NAME = re.compile(r'(\d{4,})_(easy|normal|hard|expert|master|append)')

# MASTER charts published before 2023-09-30 in Japan (musics.publishedAt).
# IDs are not chronological. Freeze the set so a build does not need the
# game database. APPEND always uses the newer rules, even on an old song.
EARLY_MASTERS = frozenset({
    1, 2, 3, 6, 8, 10, 11, 13, 15, 18, 19, 21, 22, 26, 27, 28, 36, 38, 41,
    *range(43, 53), 54, 55, 57, *range(60, 65), *range(66, 79),
    *range(81, 241), *range(242, 290), *range(291, 325), *range(326, 341),
    *range(342, 365), 370, 373, 374, 375, 379, 380, 381, 382, 386,
    393, 394, 395, 399, 400, 408, 414, 415,
})


def early_master(name):
    match = NAME.fullmatch(name)
    return bool(match and match[2] == 'master' and int(match[1]) in EARLY_MASTERS)


def digest(data):
    """The version of a chart: in the published index, in file names, in a list of marks."""
    return hashlib.sha256(data).hexdigest()[:16]


def local():
    path = ROOT / 'local.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
