# KJV Modernization: the KJVo

**The King James Version, made easier to read without changing what it says, as open, reusable data.**

This is the data behind the **KJVo**, the modern overlay on the King James
Version in the [Topaz Bible](https://topaz.bible) ("o" for overlay). Read side by side:

> **KJV:** Then said Jesus, Father, forgive them; for they know not what they do.
>
> **KJVo:** Then said Jesus, “Father, forgive them, for they know not what they do.”
> (Luke 23:34)

> **KJV:** Therefore if thou bring thy gift to the altar, and there rememberest that thy brother hath ought against thee;
>
> **KJVo:** Therefore if you bring your gift to the altar, and there remember that your brother has aught against you;
> (Matthew 5:23)

## The one rule: form, not translation

The King James text itself is never edited. Every change here is laid over it
when it is shown, and with the overlay off the reader sees the KJV word for
word. **Spelling, punctuation and layout may change; the words and what they
mean may not.** A change may alter how a word is spelled or set, but never
which word it is.

- *thou* → *you* and *believeth* → *believes* are the same words in today's
  forms, so they change.
- *wist* → *knew* would swap in another word, so it doesn't. [What we left
  unchanged](unchanged.md) lists every change we decided against, and why:
  *wist* isn't *knew*, *every one* isn't always *everyone*, Old Testament
  *yea* isn't *yes*, and *bewray* isn't *betray*.

This continues work the KJV's own editors began. The editions of 1762 and 1769
standardized its spelling and punctuation; that 1769 text is what people call
"the KJV" today.

## The layers

| Layer | What it does | Size | Status |
|---|---|---|---|
| [Word forms](words/) | *thou* → *you*, *believeth* → *believes*, *spake* → *spoke*, *shew* → *show*, *divers* → *diverse*, *stumblingblock* → *stumbling block* | 1,287 rules, 149 single-verse exceptions; 42,418 words changed | **In the KJVo** |
| [Punctuation](punctuation/) | The KJV's marks given today's weights: colons and semicolons, run-on sentences, mid-sentence capitals, dashes | 17,007 edits; 4,955 verse starts; 1,111 sentence starts | **In the KJVo** |
| [Quotation marks](quotes/) | " " and ' ' around speech, sayings and words used as words, carried over from the BSB and read against the NIV and ESV | 7,606 quotes | **In the KJVo**, still being reviewed |
| [Names](names/) | Old Testament names in the New Testament take their Old Testament spelling (*Elias* → *Elijah*, *Esaias* → *Isaiah*); given names take capitals ("called the Valley of Achor") | 1,059 names; 45 capitals | **In the KJVo** |
| [Paragraphs and poetry](breaks/) | The *Cambridge Paragraph Bible*'s (1873) paragraphs, poetry lines and stanzas | whole Bible | **In the Topaz KJV and KJVo** |
| [Pronouns for God](capitals/) | *He, Him, His* capitalized where they refer to God | | Off: the KJV never did it and most modern Bibles don't; choosing would be interpretation |
| [Headings](headings/) | Section headings written for the KJV | | Planned |

Each layer's folder explains how it was made and which calls were hard, and
lists every change it makes, so anyone can check the judgement involved.

## How the data is anchored

Every change is pinned to a word position in the Topaz KJV
(`book chapter:verse:word`), with the original word kept alongside as a check.
If the underlying text ever shifts, a mismatch shows the change needs
rechecking instead of landing on the wrong word.

The KJV text is the Cambridge 1769 edition from the CrossWire Bible Society.
Its paragraphs and poetry come from the *Cambridge Paragraph Bible*
(F. H. A. Scrivener, 1873, from eBible.org).

## Using it

- [`profile.json`](profile.json) lists the layers for software: each one's
  folder, data file and whether it starts switched on.
- `tools/` rebuilds the lists from the Topaz app's package files (Python 3):
  - `compose_profile.py` writes word rules, names, capitals and quotes into
    the app's overlay profile.
  - `build_lists.py` writes `words/`.
  - `export_punctuation.py` copies the punctuation layer here.
- [CHANGELOG.md](CHANGELOG.md) records every change, newest first, with the
  Topaz KJV package it was built against.

## Corrections

Found something we missed, or a change that's wrong? [Open an issue](https://github.com/Topaz-Bible/kjv-modernization/issues) with the verse and the word.

## Licence

The rules and lists are dedicated to the public domain under [CC0 1.0](LICENSE). Use them in your own Bible app or project for anything, with no permission or attribution needed, though a link back to [topaz.bible](https://topaz.bible) is appreciated.

The King James Version text is in the public domain outside the United Kingdom. In the UK it is under Crown rights. This repository contains rules and word lists, not the Bible text.
