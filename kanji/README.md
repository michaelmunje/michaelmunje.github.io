# Genki Kanji, N5 and N4

A study site for the kanji in Genki I and II, in sets of ten. Each kanji lists its JLPT N5/N4 and
Genki vocabulary. Each word opens a page of ten example sentences with furigana, English, a short
grammar note and audio. "Recall" builds a drill from a kanji's words or from a whole set.

It is a plain static site: no server, no accounts, no build step.

## What is in this folder

| Path | What it is |
|---|---|
| `index.html` | The whole page: layout, the kanji and word lists, and the code |
| `s/00.json` … `s/20.json` | The sentences: 1,022 words, ten each, 50 words per file |
| `audio/` | Recorded clips, `audio/BB/WWWW-NN.mp3`, plus `manifest.json` listing the words that have all ten |
| `tools/make_audio.py` | Records the clips with Kokoro |
| `tools/words.json` | The word order the clip file names are based on |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |

Only the first 31 words have audio so far (310 clips), as a sample to listen to before recording the rest. The page plays recordings for words that have them and
shows no play buttons for the rest.

## Looking at it on your computer

The page loads its data files with `fetch`, which browsers block when a page is opened straight from
disk. Serve the folder instead:

```
cd kanji-site
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Recording the rest of the audio

About 10,200 clips, roughly 8 hours of audio and 240 MB. On a two-core machine it took about
2.6 seconds per clip, so around 7 hours in total; a faster computer will be quicker.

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
