# Punctuation

**The KJV's marks set the way we punctuate today, without moving or changing a single word.**

## Why

In 1611 punctuation told you how to read aloud: comma, semicolon, colon and full
stop were pauses of growing length. Today punctuation shows grammar. The same
marks now carry different weights: a KJV colon usually does the work of our
semicolon, and a KJV semicolon is often just a comma. Read with today's eyes,
the KJV is full of run-on sentences, and every verse opens with a capital even
in the middle of a sentence, because the 1611 printing set each verse as its
own paragraph.

The KJV's punctuation has been modernized before. The 1762 and 1769 editions
did it, and that is the text people call "the KJV" today. This layer carries
on what those editors did.

## What it changes

Changes are made only to the marks around words, never to the words themselves:

| Change | Count | Example |
|---|---:|---|
| Colons and semicolons take today's weight | most of the 17,008 edits | "Let there be light: and there was light" → "Let there be light, and there was light" |
| Verse starts lowered mid-sentence | 4,955 candidates | "in my prayers, / Hearing of thy love" → "hearing" (Philemon 4–5) |
| A capital after a mid-verse **?** or **!** | 1,111 | "what is to be done for you? Would you be spoken for" (2 Kings 4:13) |
| Clause-by-clause questions joined | 254 | "How great are his signs, and how mighty are his wonders!" (Daniel 4:3) |
| Pause marks moved outside a closing parenthesis | 167 | "Casluhim, (out of whom came Philistim,) and" → "Casluhim (out of whom came Philistim), and" (Genesis 10:14) |
| Parentheses and broken-off sentences as dashes | 23 places | Galatians 2:6, Ephesians 3:1, Exodus 32:32 |

## How each mark was decided

- **New Testament:** where the KJV has a colon or semicolon, the mark takes
  the weight the SBL Greek New Testament's editors gave at the same Greek word.
- **Old Testament:** the Hebrew accents are chant marks, so they can't
  serve. The witness is the Berean Standard Bible's editors: the KJV mark takes
  the weight of the BSB's mark at the same Hebrew word, matched by Strong's
  number.
- **No witness:** a colon takes the lightest modern mark, a comma before a
  joining word ("and, but, for, that") and otherwise a semicolon. It is never a
  comma splice. A colon stays where today's colon belongs: before a name, a
  list or a quotation.
- **Verse starts:** a capital at a verse start is lowered only where the 1873
  *Cambridge Paragraph Bible* (F. H. A. Scrivener, public domain) lowers it,
  and only while the verse before it, as punctuated here, hasn't ended a
  sentence. The case is worked out from the final punctuation, not stored, so
  a full stop added at the end of one verse gives the next verse its capital
  back.

## Lines held

- **No fragments.** A new full stop is added only where both sides are whole
  sentences. Every place where one could leave a fragment was read by hand,
  and 265 were turned down ("And said unto me…", "To deliver thee…", the
  refrain of Psalm 136).
- **No marks the translators chose against.** The KJV has 350 exclamation
  marks, so where it has none, that was the translators' choice and none is
  added. Only marks the 1611 printers lacked by convention may be added
  (quotation marks: see `../quotes/`).
- **A dash never replaces a full stop.** That would join two sentences, the
  opposite of the point. A KJV **?** or **!** is never dropped.

## The data

- `punctuation.json` is the whole layer. It is copied from the Topaz KJV's
  overlay profile by `tools/export_punctuation.py`.
  - `punctuation_edits`: one entry per change, `{location, match, replace}`.
    `a` is the mark after a word and `b` the mark before it (an opening
    parenthesis). An edit applies only while the KJV still has the `match`
    mark.
  - `verse_start_lowercase`: verse starts that may be lowered, as above.
  - `sentence_starts`: words, by `chapter:verse:word`, that take a capital
    while the word before them still ends a sentence.
- `review/` holds every decision as a table, one row per place, with the KJV
  mark, the new mark and the reason:
  - `kjvo-punctuation-nt.tsv` and `-ot.tsv`: the colon and semicolon pass.
  - `kjvo-punctuation-fragment-holds.tsv`: full stops turned down.
  - `kjvo-questions.tsv`: question and exclamation marks.
  - `kjvo-parentheses.tsv` and `kjvo-dashes.tsv`: parentheses and dashes.
  - `kjvo-hand-edits.tsv`: one-off fixes, which win over every pass. They
    include "called the Valley of Achor", where a comma stood before a name.

The generator lives in the Topaz app repository
(`topaz-bible/tools/kjvo_greek_punctuation.py`), because it reads the app's
Greek and Hebrew word alignments.
