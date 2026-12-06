# Kanji / Vocab Resource for N5 and N4 Tests

A study page for the JLPT N5 and N4 kanji and vocabulary (plus the Genki I and II words). Each kanji
lists its words; each word opens a page of ten example sentences with furigana, English, a short
grammar note and audio. Words can be marked Known or Drill me (saved in the browser), drilled, and
recalled as flash cards.

It is a plain static site: no server, no accounts, no build step.

- **Kanji words:** 1,022 words under the 297 kanji (words 0–1021).
- **Other words:** 657 words on the N5 / N4 lists that aren't under any of those kanji: kana words,
  loanwords and words whose kanji are outside the lists (words 1022–1678, the `EXTRA` list in
  `index.html`). They were matched against open-anki-jlpt-decks and given sentences in the same style.
- **Words by type:** every word has a part of speech (`POSCODE` in `index.html`, one letter per word:
  v verb, n noun, N noun that takes する, i い-adj, a な-adj, d adverb, c conjunction, p pronoun /
  question word, u number, f counter / prefix / suffix, e expression, j interjection). `#words/verb`,
  `#words/other/n5` and so on list them, with recall and drills for each list.
- **Timed recall:** `#speed` is a game over a pool of 20 words, taken in the site's kanji order (N4
  first, then N5, then the other words), shuffled within the pool. Space stops the clock and shows the
  answer; space again goes on. The score is the average time (capped at 5 s). If you got it wrong,
  "Got it wrong" (`n`) counts the card as 5 s. Slow or wrong answers show an example sentence, without furigana
  or English; the あ (`f`) and EN (`l`) buttons under its loop button turn them on. Five
  answers under 2 s mark a word Known and the next word joins the pool. Hard mode (`h`) shows the word
  at sentence size. ⚙ Settings changes the number of fast answers needed (5), what counts as fast
  (2 s), the pool size (20), the wrong-answer time / cap (5 s), the card text size, and whether every
  answer shows an example sentence (off: only slow or wrong ones), saved as `kanji-speed-cfg`. Saved in
  the browser (`kanji-speed-v1`).
  `#speed/rev` is the reverse game: the English is shown and you recall the Japanese word. It keeps its
  own pool and scores (`kanji-speed-rev-v1`) and doesn't change Known marks.
  `#speed/drill` (and `#speed/drill/rev`, English → Japanese) plays every word marked Drill me. Nothing
  becomes Known by itself: after the answer, ✓ Mark Known (`y`) marks the word Known and it leaves the
  pool. Enough fast answers only show the word as "ready". Its scores are kept separately
  (`kanji-speed-drill-v1`, `kanji-speed-drillrev-v1`). The Drill page links to both.
- **Known words:** `#known` goes through every word marked Known, one at a time, with a random example
  sentence. Furigana and English start hidden; the あ (`f`) and EN (`l`) buttons show them (the same
  setting as Timed recall). `e` picks another sentence, `n` moves a forgotten word to Drill me, and
  the page carries on from the last word shown.
  `#known/rev` is the reverse: it shows the English meaning, and space shows the Japanese word.
- **Simple pass:** `#pass/n4` and `#pass/n5` go through every word under that level's kanji, showing the
  word and all ten of its Japanese example sentences (あ and EN toggles, play all), in a shuffled order
  that is saved (`kanji-pass-order-n4`) so you can carry on; Shuffle makes a new order. `y` / `n` mark
  the word Known / Drill me.
- **Grammar:** `#grammar/n4` lists 126 N4 grammar points and `#grammar/n5` 68 N5 points. Each point
  (`#grammar/n4/<key>`) has an explanation, how to form it, and example sentences with furigana,
  English, a grammar note and audio: 20 per N4 point, one per N5 point. The data is `g/n4.json` and
  `g/n5.json`; the audio is `audio/g/<level>/<key>-NN.mp3`, with `audio/g/manifest.json` listing the
  points that have all their clips (`tools/make_grammar_audio.py` records them).
  The grammar pages link short printable PDFs (`pdf/n4-grammar.pdf` 96 pages, `pdf/n5-grammar.pdf` 27
  pages): each point's explanation and how to make it, then five example sentences (N4) with English,
  without the grammar notes, furigana only on kanji above N4. `tools/make_grammar_pdf.py` rebuilds them
  with headless Chrome.
- **N4 other vocab:** `#pass/other` is the same pass over the 366 N4 words that aren't written with
  N5 / N4 kanji (kana words, loanwords, words with harder kanji), shuffled.
- **N4 JLPT practice:** `#jlpt` has 301 original questions in the style of the test: vocabulary
  (もんだい3 choose the word, 4 same meaning, 5 usage), grammar (もんだい1 form, 2 ★ order, 3 text
  grammar) and reading (もんだい4–6, with passages and notices). They lean on everyday N4 / N5 words
  written in kana. Every question has a translation, the reason for the answer and why each other
  option is wrong. Furigana show as on the test (only on kanji above N4), `f` shows them all. Practice
  by section, mixed (20), or the questions you last got wrong; results are saved as `kanji-jlpt-v1`.
  The data is `jlpt/n4.json` (written by Claude Sonnet, every question reviewed by Claude Opus).
- **Reset & review:** `#review` (all words) or `#review/<list>` (e.g. `#review/verb`) clears the marks on
  those words, then recalls them in a set of 20 (N5 first). A word right on the first try, or after
  three right answers once missed, is marked Known and the next word joins the set; misses are marked Drill me. Each list's session is saved in
  the browser (`kanji-review-v2`), so it can be continued later.

## What is in this folder

| Path | What it is |
|---|---|
| `index.html` | The whole page: layout, the kanji and word lists, and the code |
| `s/00.json` … `s/33.json` | The sentences: 1,679 words, ten each, 50 words per file, in word order |
| `audio/` | Sentence clips `audio/BB/WWWW-NN.mp3`, `manifest.json` listing words with all ten, and single-word clips `audio/w/WWWW.mp3` |
| `tools/make_audio.py` | Records the sentence clips with Kokoro |
| `g/n4.json`, `g/n5.json` | The grammar points: explanation, form and example sentences |
| `jlpt/n4.json` | The N4 JLPT practice questions |
| `pdf/` | Printable grammar PDFs |
| `tools/make_grammar_audio.py` | Records the grammar example sentences |
| `tools/make_grammar_pdf.py` | Builds the grammar PDFs |
| `tools/make_word_audio.py` | Records each word on its own ("word, です.") |
| `tools/words.json` | The word order the file names are based on |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

## Looking at it on your computer

The page loads its data files with `fetch`, which browsers block when a page is opened straight from
disk. Serve the folder instead:

```
cd kanji-site
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Recording the audio

About 16,800 sentence clips. Each takes about 2.7 seconds on four CPU cores; running four copies
with different `--words` ranges side by side is the quickest way.

```
pip install kokoro-onnx "misaki[ja]" pyopenjtalk soundfile numpy
python3 tools/make_audio.py
```

- The first run downloads the Kokoro model (about 350 MB) into `tools/models/`. Do not commit that
  folder; `.gitignore` already leaves it out.
- It skips clips that already exist, so you can stop it and start it again.
- `python3 tools/make_audio.py --words 50-99` records only that range of words.
- `python3 tools/make_audio.py --dry-run` checks the pronunciations without recording.
- Sentences 5 and 10 of every word use the male voice (`jm_kumo`); the rest use the female voice
  (`jf_alpha`). Change `MALE_SLOTS` at the top of the script for a different split.

Readings are taken from the furigana written in each sentence. The dictionary inside the script is
only used to find word boundaries and particles, because on its own it misreads about one sentence
in ten (for example 日本 as にっぽん).

## Putting it on GitHub Pages

1. Create a public repository and push this folder's contents to it.
2. In the repository, open Settings, then Pages, and choose "Deploy from a branch", branch `main`,
   folder `/ (root)`.
3. The site appears at `https://<your-user>.github.io/<repository>/` after a minute or two.

A published Pages site can be up to 1 GB, so the full audio fits.

## Credits and licences

This content is largely AI generated. The example sentences, translations and grammar notes were
written and reviewed by Claude models from Anthropic: Claude Sonnet wrote them, Claude Opus reviewed
every sentence, and Claude Fable 5.2 ran the process, made the final checks and built the page.
Mistakes are still possible.

- Audio: generated with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0). The
  male voice derives from the [Koniwa](https://github.com/koniwa/koniwa) corpus (CC BY 3.0).
- JLPT N5 and N4 word lists: [open-anki-jlpt-decks](https://github.com/jamsinclair/open-anki-jlpt-decks)
  (MIT), which is based on the lists at tanos.co.uk.
- Genki chapter vocabulary: the words taught in Genki I and II (The Japan Times). This site is not
  affiliated with the textbook or its publisher.

The same credit appears at the bottom of the page. The audio line shows only when recordings are
present.
