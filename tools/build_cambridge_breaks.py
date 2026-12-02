#!/usr/bin/env python3
"""Paragraph and poetry breaks of the Cambridge Paragraph Bible (Scrivener, 1873), placed on the KJV's words.

Source: eBible.org's "KJV Cambridge Paragraph Bible" (engkjvcpb), public domain, as USFM
(https://ebible.org/find/details.php?id=engkjvcpb). Its \\p, \\m, \\q1/\\q2 and \\b lines are Scrivener's
paragraphs, poetry lines and stanza breaks. They become Topaz package markers, the same way the
BSB's are made (topaz/scripts/bsb_pass2_usfm.py):

  \\p, \\m          paragraph                      (\\m: prose taking up again after poetry)
  \\q1, \\q2        line_break, level 1 or 2       and the verse joins a poetic region
  \\b               stanza_break inside poetry, paragraph outside it

A break is placed right after the KJV word that matches the last word before it (the two texts differ
in a few words; the words are matched in order). Words the two print differently but spell with the
same letters ("evildoers" / "evil doers", "to day" / "today") are stepped over letter by letter, so the
break still opens the same line.

Scrivener sets every Psalm line at one level. A verse's opening line is level 1 and a later line steps
in (level 2), the answering half of the couplet. A later line goes back out to level 1 only where the
line before it was already an answering half and the BSB opens a new couplet there (two couplets in one
verse, Ps 22:14). The BSB line a Scrivener line falls in is found by its Hebrew words: the first KJV
word whose Strong's number points into one BSB line decides, else a vote of all its words. The line
positions stay Scrivener's.

Reads: keyway-data/sources/kjv-cambridge-paragraph-ebible/usfm/*.usfm and the app's KJV package.
Writes: breaks/cambridge/breaks.json, and with --apply the markers into the KJV package zip
(replacing its paragraph marks, which follow the 1611 ¶ signs; headings stay).

Run:  python3 tools/build_cambridge_breaks.py [--apply]
"""
import collections, difflib, json, re, sys, zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO.parent / 'keyway-data' / 'sources' / 'kjv-cambridge-paragraph-ebible' / 'usfm'
PKG = REPO.parent / 'topaz-bible' / 'assets' / 'packages' / 'eng.bible.kjv.zip'
OUT = REPO / 'breaks' / 'cambridge'
BREAKS = {'p', 'm', 'q1', 'q2', 'q3', 'b', 'nb', 'mi', 'pi'}
LEVEL_BOOKS = {'PSA'}  # books whose line levels come from the BSB


def norm(t):
    return re.sub(r'[^a-z]', '', t.lower())


def read_usfm(path):
    """{(chapter, verse): {'words': [...], 'breaks': [(word offset, marker)]}} and the verses set as poetry."""
    text = path.read_text(encoding='utf-8')
    text = re.sub(r'\\f .*?\\f\*|\\x .*?\\x\*', ' ', text)
    verses, poetry = collections.defaultdict(lambda: {'words': [], 'breaks': []}), set()
    ch = v = 0
    pending, mode, in_title = [], None, False
    for tok in re.findall(r'\\[a-z0-9]+\*?|[^\s\\]+', text):
        if tok.startswith('\\'):
            m = tok[1:]
            if m in ('c', 'cp'):
                # \cp: the chapter as the KJV prints it (the Additions to Esther, placed by the Hebrew).
                in_title = 'c'
                continue
            if m in ('v', 'vp'):
                # \vp: the verse number as the KJV prints it, where \v follows the Greek order.
                in_title = 'v'
                continue
            if m == 'vp*':
                continue
            if m == 'd':
                in_title = 'd'
                continue
            if m.rstrip('*') in ('add', 'sc', 'nd', 'w', 'wj', 'qs', 'it', 'bd', 'em', 'tl'):
                continue
            if m in BREAKS:
                in_title = False
                if m == 'b':
                    pending.append('stanza' if mode == 'q' else 'p')
                elif m != 'nb':
                    pending.append(m)
                    mode = 'q' if m.startswith('q') else 'p'
                continue
            in_title = 'skip'  # headings, titles, introductions
            continue
        if in_title == 'c':
            ch, v, in_title, pending = int(tok), 0, False, []
            continue
        if in_title == 'v':
            v, in_title = int(re.match(r'\d+', tok)[0]), False
            continue
        if in_title in ('d', 'skip') or not ch or not v:
            continue
        rec = verses[(ch, v)]
        for p in pending:
            rec['breaks'].append((len(rec['words']), p))
        pending = []
        if mode == 'q':
            poetry.add((ch, v))
        rec['words'].append(tok)
    return verses, poetry


def place(cpb_words, kjv_tokens):
    """CPB word offset → KJV token number, for the words that match."""
    a = [norm(w) for w in cpb_words]
    b = [norm(t['t']) for t in kjv_tokens]
    m = {}
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for d in range(blk.size):
            m[blk.a + d] = kjv_tokens[blk.b + d]['n']
    return m


def main():
    z = zipfile.ZipFile(PKG)
    books = [b['book_id'] for b in json.loads(z.read('manifest.json'))['books']]
    files = {p.name[3:6]: p for p in SRC.glob('*.usfm')}
    out, counts, problems = {}, collections.Counter(), []
    for bk in books:
        if bk not in files:
            problems.append(f'{bk}: not in the Cambridge USFM')
            continue
        verses, poetry = read_usfm(files[bk])
        K = json.loads(z.read(f'{bk}.json'))
        book = {'markers': {}, 'poetic_regions': []}
        firsts = {}  # "c:v" → the verse's first word after any Psalm title
        run = None
        for c in K['chapters']:
            for vv in c['verses']:
                key = (c['chapter'], vv['verse'])
                body = [t for t in vv['tokens'] if 'pre' not in (t.get('f') or [])]
                rec = verses.get(key)
                if rec is None:
                    if any(norm(t['t']) for t in body):  # not a "…" placeholder
                        problems.append(f'{bk} {key[0]}:{key[1]}: verse not in the Cambridge USFM')
                    continue
                if body:
                    firsts[f'{key[0]}:{key[1]}'] = body[0]['n']
                m = place(rec['words'], body)
                marks = []
                for off, kind in rec['breaks']:
                    if off == 0:
                        n = body[0]['n'] if body else 1
                    else:
                        # Right after the last matched word before the break, so a word the two texts
                        # word differently ("or who" / "And who") goes with the line it opens.
                        pj = next((j for j in range(off - 1, -1, -1) if j in m), None)
                        prev = m[pj] if pj is not None else body[0]['n'] - 1
                        # Unmatched words between that word and the break are spelled or joined
                        # differently ("evildoers" / "evil doers"): step over the KJV words that
                        # spell the same letters, so the break still opens the same line.
                        gap = ''.join(norm(w) for w in rec['words'][(pj + 1 if pj is not None else 0):off])
                        n, got = prev + 1, ''
                        if gap:
                            nums = {t['n']: norm(t['t']) for t in body}
                            k = prev + 1
                            while k in nums and len(got) < len(gap) and gap.startswith(got + nums[k]):
                                got += nums[k]
                                k += 1
                            if got == gap:
                                n = k
                        if m.get(off) is not None and got != gap:
                            n = m[off]  # the break's own word is matched: trust it
                        n = n if n <= body[-1]['n'] else None
                        if n is None:
                            problems.append(f'{bk} {key[0]}:{key[1]}: break before word {off + 1} not placed')
                            continue
                    if kind in ('p', 'm', 'mi', 'pi'):
                        mk = {'type': 'paragraph', 'position': n}
                    elif kind == 'stanza':
                        mk = {'type': 'stanza_break', 'position': n}
                    else:
                        mk = {'type': 'line_break', 'position': n, 'level': 2 if kind in ('q2', 'q3') else 1}
                    # Chapter starts are breaks already; a paragraph there adds nothing.
                    if mk['type'] == 'paragraph' and key[1] == 1 and n == (body[0]['n'] if body else 1):
                        continue
                    if mk not in marks:
                        marks.append(mk)
                        counts[mk['type']] += 1
                if marks:
                    book['markers'][f'{key[0]}:{key[1]}'] = marks
                loc = f'{bk}.{key[0]:03}.{key[1]:03}'
                if key in poetry:
                    if run and run['chapter'] == key[0]:
                        run['end'] = loc
                    else:
                        run = {'start': loc, 'end': loc, 'chapter': key[0]}
                        book['poetic_regions'].append(run)
                else:
                    run = None
        if bk in LEVEL_BOOKS:
            bsb_levels(bk, book['markers'], counts, firsts)
        for r in book['poetic_regions']:
            r.pop('chapter', None)
        counts['poetic_regions'] += len(book['poetic_regions'])
        out[bk] = book
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump({'source': 'The Cambridge Paragraph Bible, ed. F. H. A. Scrivener (1873), via eBible.org engkjvcpb '
                         '(public domain): https://ebible.org/find/details.php?id=engkjvcpb',
               'anchors': 'position = word number in the Topaz KJV package verse',
               'kjv_package': json.loads(z.read('manifest.json'))['package_version'],
               'books': out}, open(OUT / 'breaks.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    (OUT / 'problems.txt').write_text('\n'.join(problems) + '\n')
    print(dict(counts), len(problems), 'problems')
    if '--apply' in sys.argv:
        apply(z, out)


def bsb_levels(bk, markers, counts, firsts):
    """Set each line_break's level from the BSB line its Hebrew words fall in (see the docstring)."""
    argv, sys.argv = sys.argv, sys.argv[:1]  # build_quotes reads a package folder from argv
    sys.path.insert(0, str(REPO / 'tools'))
    import build_quotes as B
    sys.argv = argv
    bsb = B.read(B.bsb_zip, f'{bk}.json')
    kw, bw = B.kjv_chapters(bk), B.bsb_chapters(bsb)
    blines = {(c['chapter'], v['verse']): sorted((m['position'], m.get('level', 1)) for m in v.get('markers', [])
                                                 if m['type'] == 'line_break')
              for c in bsb['chapters'] for v in c['verses']}
    prev = 1
    for key, marks in markers.items():
        ch, vs = map(int, key.split(':'))
        lines = sorted((m for m in marks if m['type'] == 'line_break'), key=lambda m: m['position'])
        bl = blines.get((ch, vs), [])

        def bline(n):
            hit = None
            for j, (p, lv) in enumerate(bl):
                if p <= n:
                    hit = (j, lv)
            return hit

        kwords = [w for w in kw.get(ch, []) if w.v == vs and w.S]
        bwords = [w for w in bw.get(ch, []) if w.v == vs]
        for i, m in enumerate(lines):
            end = lines[i + 1]['position'] if i + 1 < len(lines) else 10 ** 6
            votes, first = collections.Counter(), None
            for w in kwords:
                if m['position'] <= w.n < end:
                    hits = {bline(x.n) for x in bwords if x.S & w.S} - {None}
                    for h in hits:
                        votes[h[1]] += 1
                    if first is None and len(hits) == 1:
                        first = next(iter(hits))[1]
            bsb = first or (votes.most_common(1)[0][0] if votes else (1 if m['position'] == 1 else 2))
            counts['bsb_level' if votes else 'place_level'] += 1
            # Levels follow Scrivener's own lines. The BSB often splits one of his lines in two, so its
            # level alone misleads ("O my God, I cry in the daytime… / and in the night season" are one
            # BSB couplet each, yet Scrivener's second line answers his first). So: a verse's opening
            # line is level 1; a later line steps in (2), unless the line before it was already the
            # answering half and the BSB opens a new couplet here (Ps 22:14, two couplets in one verse).
            if i == 0 and m['position'] == firsts.get(key):
                level = 1
            elif prev == 2 and bsb == 1:
                level = 1
            else:
                level = 2
            m['level'] = prev = level


def apply(z, out):
    files = {n: z.read(n) for n in z.namelist()}
    for bk, book in out.items():
        K = json.loads(files[f'{bk}.json'])
        for c in K['chapters']:
            for vv in c['verses']:
                keep = [m for m in vv.get('markers', []) if m['type'] not in ('paragraph', 'line_break', 'stanza_break')]
                new = book['markers'].get(f"{c['chapter']}:{vv['verse']}", []) + keep
                if new:
                    vv['markers'] = new
                else:
                    vv.pop('markers', None)
        K['poetic_regions'] = book['poetic_regions']
        files[f'{bk}.json'] = json.dumps(K, ensure_ascii=False, separators=(',', ':')).encode()
    m = json.loads(files['manifest.json'])
    m['distribution_revision'] += 1
    m['package_version'] = m['package_version'].rsplit('.', 1)[0] + f".{m['distribution_revision']}"
    files['manifest.json'] = json.dumps(m, ensure_ascii=False, indent=2).encode()
    with zipfile.ZipFile(str(PKG) + '.tmp', 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as w:
        for n, d in files.items():
            w.writestr(n, d)
    Path(str(PKG) + '.tmp').replace(PKG)
    print('applied →', m['package_version'])


main()
