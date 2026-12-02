"""Copy the KJVo punctuation layer into this repository (punctuation/).

The punctuation is generated in the Topaz app repository
(topaz-bible/tools/kjvo_greek_punctuation.py) and lives in the KJV's overlay profile
(topaz/packages/eng.bible.kjv/eng.bible.kjv.mod.json). This copies its three fields and the
review tables here, so the layer can be read and reused like the others. Plain Python 3.

    python3 tools/export_punctuation.py
"""
import json, shutil, pathlib
REPO = pathlib.Path(__file__).resolve().parent.parent
TOPAZ = REPO.parent
MOD = TOPAZ / 'topaz/packages/eng.bible.kjv/eng.bible.kjv.mod.json'
DOCS = TOPAZ / 'topaz-bible/docs'
OUT = REPO / 'punctuation'

m = json.loads(MOD.read_text())
data = {
    'about': 'KJVo punctuation: changes to the marks around KJV words, never the words. '
             'See punctuation/README.md.',
    'punctuation_edits': m['punctuation_edits'],
    'verse_start_lowercase': m['verse_start_lowercase'],
    'sentence_starts': m['sentence_starts'],
}
(OUT / 'punctuation.json').write_text(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
for f in sorted(DOCS.glob('kjvo-*.tsv')):
    shutil.copy(f, OUT / 'review' / f.name.replace('-2026-11-30', ''))
n_vs = sum(len(v) for v in m['verse_start_lowercase'].values()) if isinstance(m['verse_start_lowercase'], dict) else len(m['verse_start_lowercase'])
n_ss = sum(len(v) for v in m['sentence_starts'].values()) if isinstance(m['sentence_starts'], dict) else len(m['sentence_starts'])
print(f"{len(m['punctuation_edits'])} punctuation edits, {n_vs} verse starts, {n_ss} sentence starts; "
      f"{len(list((OUT / 'review').glob('*.tsv')))} review tables")
