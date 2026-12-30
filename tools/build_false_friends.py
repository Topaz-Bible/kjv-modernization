#!/usr/bin/env python3
"""Check false-friends/replacements.csv against the Topaz KJV package and write its pages.

Fails unless the package's `word_swaps` (mod.json) are exactly the listed replacements and every
one sits on the KJV word it names, and unless every change bigger than one word for one word has
its reason in reasons.csv. Then writes false-friends/every-place.md, false-friends/reasons.md and
the two generated tables in false-friends/README.md.

A row whose `shown` is empty is a word that isn't shown, because the replacement on the word after
it says it all ("by and by" → "immediately"). It isn't counted as a place of its own.

Run:  python3 tools/build_false_friends.py [path/to/eng.bible.kjv.zip]
"""
import collections, csv, json, re, sys, zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HERE = REPO / 'false-friends'
ZIP = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO.parent / 'topaz-bible' / 'assets' / 'packages' / 'eng.bible.kjv.zip'
z = zipfile.ZipFile(ZIP)
mod = json.loads(z.read('mod.json'))
version = json.loads(z.read('manifest.json'))['package_version']
names = dict(re.findall(r"([1-4A-Z]{3}) ([^|']+)", re.search(r"BN = dict\(.*?'{3}(.*?)'{3}", (REPO / 'tools' / 'build_lists.py').read_text(), re.S).group(1)))

rows = list(csv.DictReader(open(HERE / 'replacements.csv')))
left = list(csv.DictReader(open(HERE / 'left-as-is.csv')))
at = lambda r: (r['book'], int(r['chapter']), int(r['verse']), int(r['position']))
listed = {at(r): (r['kjv'], r['shown']) for r in rows}
packed = {tuple(s['location'][k] for k in ('book_id', 'chapter', 'verse', 'token')): (s['match']['text'], s['replace']['text'])
          for s in mod['word_swaps']}
assert len(listed) == len(rows) and listed == packed, 'the list and the package differ'

verses = {}
for book in {r['book'] for r in rows + left}:
    for c in json.loads(z.read(f'{book}.json'))['chapters']:
        for v in c['verses']:
            verses[book, c['chapter'], v['verse']] = v['tokens']


def words(r):
    tokens = verses[at(r)[:3]]
    i = next(i for i, t in enumerate(tokens) if t['n'] == at(r)[3])
    assert tokens[i]['t'] == r['kjv'], r
    return tokens, i


place = lambda r: f"{names[r['book']]} {r['chapter']}:{r['verse']}"
for r in left:
    words(r)

# Reasons: every place in these word groups, and every phrase change anywhere, needs one.
reasons = list(csv.DictReader(open(HERE / 'reasons.csv')))
covered = collections.Counter()
for q in reasons:
    where, a, b = (q['book'], int(q['chapter']), int(q['verse'])), int(q['first']), int(q['last'])
    span = [t for t in verses[where] if a <= t['n'] <= b]
    assert re.findall(r'\w+', q['kjv']) == re.findall(r'\w+', ' '.join(t['t'] for t in span)), q
    you = lambda t: 'you' if t in ('ye', 'thou', 'thee') else t
    shown = ' '.join(listed.get((*where, t['n']), (0, you(t['t'])))[1] for t in span)
    assert q['shown'].split() == shown.split() and q['why'], (q, shown)
    covered.update((*where, t['n']) for t in span if (*where, t['n']) in listed)
assert max(covered.values()) == 1
explained = {q['word'] for q in reasons}
for r in rows:
    assert at(r) in covered or (r['word'] not in explained and len(r['shown'].split()) == 1), ('no reason given', r)
    if not r['shown']:
        assert not next(t for t in verses[at(r)[:3]] if t['n'] == at(r)[3]).get('a'), ('a dropped word carries punctuation', r)

groups = collections.defaultdict(list)
for r in rows:
    if not r['shown']:
        continue
    groups[r['word']].append(r)
order = sorted(groups, key=lambda w: -len(groups[w]))
shown_rows = sum(map(len, groups.values()))

out = ['# Every replaced word\n', f'{shown_rows} places, from KJV package {version}. The King James words, with the replaced one in bold.\n']
for w in order:
    out += [f'## {w.capitalize()} ({len(groups[w])})\n', '| Place | King James | Shown as |', '|---|---|---|']
    for r in groups[w]:
        tokens, i = words(r)
        show = lambda ts: ' '.join((t.get('b') or '') + t['t'] + (t.get('a') or '') for t in ts)
        t, first = tokens[i], i
        while first and listed.get((*at(r)[:3], tokens[first - 1]['n']), (0, 1))[1] == '':
            first -= 1
        text = f"{'… ' if first > 7 else ''}{show(tokens[max(0, first - 7):first])} **{' '.join(x['t'] for x in tokens[first:i + 1])}**{t.get('a') or ''} {show(tokens[i + 1:i + 7])}{' …' if i + 7 < len(tokens) else ''}"
        out.append(f"| {place(r)} | {text.strip()} | {r['shown']} |")
    out.append('')
(HERE / 'every-place.md').write_text('\n'.join(out))

kinds = collections.Counter(q['kind'] for q in reasons)
out = ['# Why each of these changed\n',
       f'Most replacements in the optional layer are one plain word for another. These {len(reasons)} need more than that: '
       'the words are still in use, so a reader may not see that anything is wrong, and some need a second word or a phrase. '
       'Each place has its reason here. Written from [reasons.csv](reasons.csv) by `tools/build_false_friends.py`, which '
       'fails if a phrase change has no reason.\n',
       '| Kind of change | Places |', '|---|---:|'] + [f'| {k.capitalize()} | {n} |' for k, n in kinds.most_common()] + ['']
for w in ('by and by', 'thought', 'want', 'would', 'will'):
    mine = [q for q in reasons if q['word'] == w]
    out += [f'## {w.capitalize()} ({len(mine)})\n', '| Place | King James | Shown as | Greek or Hebrew | Why |', '|---|---|---|---|---|']
    out += [f"| {place(q)} | {q['kjv']} | {q['shown']} | {q['underneath']} | {q['why']} |" for q in mine] + ['']
assert explained == {'by and by', 'thought', 'want', 'would', 'will'}
(HERE / 'reasons.md').write_text('\n'.join(out))

table = ['| King James | Places | Shown as |', '|---|---:|---|']
for w in order:
    n = collections.Counter(r['shown'].lower() for r in groups[w])
    table.append(f"| {w} | {len(groups[w])} | {', '.join(f'{s} ({k})' for s, k in n.most_common())} |")
table.append(f'| **All** | **{shown_rows}** | |')
stays = ['| Word | Place | Why it stays |', '|---|---|---|']
why = collections.OrderedDict()
for r in left:
    where = why.setdefault((r['word'], r['why']), [])
    if place(r) not in where:
        where.append(place(r))
stays += [f"| {w} | {'; '.join(p)} | {y} |" for (w, y), p in why.items()]
readme = (HERE / 'README.md').read_text()
for tag, lines in (('counts', table), ('left', stays)):
    readme = re.sub(rf'(<!-- {tag}: [^\n]*-->\n).*?(<!-- /{tag} -->)', lambda g: g[1] + '\n'.join(lines) + '\n' + g[2], readme, flags=re.S)
(HERE / 'README.md').write_text(readme)
print(f'KJV {version}: {shown_rows} replacements in {len({at(r)[:3] for r in rows})} verses; {len(left)} left as they are; {len(reasons)} reasons')
