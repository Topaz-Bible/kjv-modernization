# False friends: words that now mislead

**An optional step past the KJVo, off unless the reader turns it on.** The KJVo changes how the King James
Bible's own words are spelled and set. This layer replaces words, and says so.

A *false friend* is a word you know, meaning something you don't expect. "Suffer the little children" isn't
about suffering, and "meat" isn't always meat. In 1611 these were the plain words for *allow* and *food*.

With the KJVo on, its second box, **"Also replace archaic words"**, shows these words in today's
English, and the Bible is labelled **KJVo+**, on the page and on every copied verse. Tap a replaced word and the popup says which word the King James has there.

## How this differs from the KJVo

| | KJVo | False friends |
|---|---|---|
| Changes | the form of a word | the word itself |
| Replacements for one word | one, that nobody would argue with | as many as its verses need |
| Starts | on | off |

Choosing between replacements is a kind of translating. That is why this is separate, and why every
choice is listed.

## How each replacement was chosen

1. **It says what the KJV's word meant**, not what we think the KJV should have said. The translators'
   choices stand.
2. **One word for one word.** Nothing is added or dropped around it, so every change can be traced. That
   rules out some natural phrasings: "let the children come" would need the KJV's "to" taken away, so
   "suffer" becomes "allow".
3. **The place decides.** Every place was read in its verse, with the Hebrew or Greek word where it is linked.
4. **Where today's meaning already fits, the word stays.**

## The words

<!-- counts: written by tools/build_false_friends.py -->
| King James | Places | Shown as |
|---|---:|---|
| meat | 331 | food (161), grain (133), foods (16), table (15), eat (5), provision (1) |
| corn | 107 | grain (106), grainfloor (1) |
| suffer | 99 | allow (46), allowed (26), permit (6), endure (6), tolerate (4), allows (4), permitted (4), endured (1), allowing (1), bear (1) |
| save | 67 | except (66), less (1) |
| charity | 29 | love (28), lovingly (1) |
| conversation | 24 | conduct (20), way (1), company (1), life (1), citizenship (1) |
| prevent | 22 | meet (6), confronted (5), precede (3), preceded (2), forestalled (2), met (1), overtaken (1), anticipates (1), anticipated (1) |
| carriage | 11 | baggage (9), goods (1), loads (1) |
| quick | 9 | living (6), alive (3) |
| let | 6 | hindered (2), keep (1), hinder (1), restrains (1), restrain (1) |
| virtue | 6 | power (4), working (1), strength (1) |
| **All** | **711** | |
<!-- /counts -->

### Notes on the choices

- **Suffer** becomes *permit* where the Greek is ἐπιτρέπω, "give permission" (Matthew 19:8), and *allow*
  for the other places that mean letting something happen. "How long shall I suffer you?" (Matthew 17:17)
  is *endure*. Where it means going through pain or loss, it stays.
- **Meat** becomes *food*, except in set phrases: "sat at meat" is *sat at table*, "sat down to meat" is
  *sat down to eat*, and "meat offering", which had no meat in it, is *grain offering* (Leviticus 2:1).
- **Corn** becomes *grain*. "Corn" meant any grain, and in Britain it still can; American readers picture maize.
- **Conversation** becomes *conduct*, but *citizenship* in Philippians 3:20, *way* in Psalm 50:23, *life* in
  Ephesians 2:3 and *company* in Wisdom 8:16.
- **Prevent** meant "come before", which has no single word today, so it varies the most.
- **Let** meaning "hinder" is a different old word from "let" meaning "allow". Only the "hinder" ones change.
- **Virtue** becomes *power* where power goes out of Jesus to heal. Where it means goodness it stays.
- **Save** becomes *except*. It was in the KJVo until 2026-12-25; it moved here because "but" or "only" fits
  some places as well as "except" does ([every place and its Hebrew or Greek](save-except.md)).

Now and then a replacement meets the same word already in the verse: "Provides her food in the summer, and
gathers her food in the harvest" (Proverbs 6:8). The KJV has two words there, *meat* and *food*.

## Read near these words and left alone

<!-- left: written by tools/build_false_friends.py -->
| Word | Place | Why it stays |
|---|---|---|
| quick | Isaiah 11:3; Wisdom 7:22; Wisdom 8:11; Sirach 31:22 | today’s sense fits: swift, lively |
| virtue | Wisdom 4:1; Wisdom 5:13; 2 Maccabees 6:31; 2 Maccabees 10:28; 2 Maccabees 15:12; Philippians 4:8; 2 Peter 1:3; 2 Peter 1:5 | today’s sense fits: goodness or courage |
| prevent | 1 Maccabees 6:27 | today’s sense fits: stop them |
| suffer | Luke 22:51 | the Greek may mean “let them go this far” or “no more of this”; every one-word choice picks a side |
| meat | Acts 15:29 | some modern translations say “meat” here, from the context |
| meat | 1 Corinthians 3:2 | “milk… not meat” is a contrast a reader follows; “milk… not food” would not make sense |
| suffer | 2 Corinthians 11:19 | “suffer fools gladly” is still said, and understood |
<!-- /left -->

"Suffer" meaning to go through pain or loss, "save" meaning to rescue, and "let" meaning to allow are
everyday English and aren't listed.

## The files

- [`every-place.md`](every-place.md): every replacement, with the King James words around it
- [`replacements.csv`](replacements.csv): the same as data; `position` counts the verse's words from 1
- [`left-as-is.csv`](left-as-is.csv): the places left alone, and why

`tools/build_false_friends.py` checks the list against the Topaz KJV package, word by word, and writes the pages.

Think a choice is wrong? [Open an issue](https://github.com/Topaz-Bible/kjv-modernization/issues) with the
verse and the word you'd use.
