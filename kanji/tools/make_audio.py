#!/usr/bin/env python3
"""Record every example sentence with the Kokoro speech model.

Run from the site folder:   python tools/make_audio.py
It writes audio/BB/WWWW-NN.mp3 (batch, word number, sentence number) and audio/manifest.json,
which tells the page which words have recordings. It skips clips that already exist, so it can be
stopped and started again. Sentences 5 and 10 of every word use the male voice, the rest the female.

Needs:  pip install kokoro-onnx "misaki[ja]" pyopenjtalk soundfile numpy
The model files (about 350 MB) are downloaded to tools/models/ on the first run.

Readings come from the furigana written in each sentence. The dictionary is only used to find word
boundaries and particles, because on its own it misreads about one sentence in ten (日本 as にっぽん).
"""
import argparse, json, re, sys, time, urllib.request
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
MODELS = Path(__file__).resolve().parent / "models"
RELEASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FEMALE, MALE, MALE_SLOTS = "jf_alpha", "jm_kumo", (5, 10)
K = "一-鿿々"
PUNCT = {"、": ",", "。": ".", "？": "?", "！": "!", "「": "", "」": "", "『": "", "』": "", "・": "", "…": ","}

def hira(s): return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)
def kata(s): return "".join(chr(ord(c) + 0x60) if "ぁ" <= c <= "ゖ" else c for c in s)
def plain(s): return re.sub(r"\[[^\]]*\]", "", s)

def segments(jp):
    """The sentence as (text, reading, is_kanji_run) pieces: 食[た]べ物[もの] -> 食/た, べ/べ, 物/もの."""
    out, pos = [], 0
    for m in re.finditer(rf"([{K}A-Z0-9]+)\[([^\]]+)\]", jp):
        out += [(c, c, False) for c in jp[pos:m.start()]]
        out.append((m.group(1), m.group(2), True))
        pos = m.end()
    out += [(c, c, False) for c in jp[pos:]]
    return out

def long_vowels(k):
    """きょう -> キョー, せんせい -> センセー, for readings taken from furigana."""
    k = re.sub(r"([オコソトノホモヨロゴゾドボポョ])ウ", r"\1ー", k)
    return re.sub(r"([エケセテネヘメレゲゼデベペ])イ", r"\1ー", k)

def spoken(jp, frontend):
    """Words of the sentence as katakana pronunciations, with our own readings where the dictionary differs.
    Returns (list of words, number of places where our reading replaced the dictionary's)."""
    segs = segments(jp)
    text = "".join(s[0] for s in segs)
    nodes = frontend(text)
    if "".join(n["string"] for n in nodes) != text:        # the dictionary rewrote something: fall back
        nodes = [dict(string=s[0], read=kata(s[1]), pron=long_vowels(kata(s[1])) if s[2] else kata(s[1]),
                      pos="", pos_group1="") for s in segs]
    bounds, p = set(), 0                                   # places where a word may end
    for t, _, _ in segs:
        p += len(t); bounds.add(p)
    seg_at, p = {}, 0
    for s in segs:
        seg_at[p] = s; p += len(s[0])
    words, swaps, i, pos, last = [], 0, 0, 0, ""
    while i < len(nodes):
        j, end = i, pos
        while True:                                        # take dictionary words until we are not inside a kanji run
            end += len(nodes[j]["string"]); j += 1
            if end in bounds or j >= len(nodes): break
        group = nodes[i:j]
        ours_parts, q = [], pos
        while q < end and q in seg_at:
            ours_parts.append(seg_at[q]); q += len(seg_at[q][0])
        ours = "".join(s[1] for s in ours_parts)
        theirs = "".join(n["read"] for n in group)
        if all(n["string"] in PUNCT or not re.search(rf"[{K}ぁ-ゖァ-ヶーA-Za-z0-9]", n["string"]) for n in group):
            mark = "".join(PUNCT.get(n["string"], "") for n in group)
            if words and mark: words[-1] += mark[0]
        elif hira(ours) == hira(theirs) or not any(s[2] for s in ours_parts):
            for n in group:                                # same reading: keep the dictionary's pronunciation
                # endings, suffixes, counters and the digits of one number stay attached to their word
                glue = (n["pos"] == "助動詞" or (n["pos"] == "助詞" and n["pos_group1"] == "接続助詞")
                        or n["pos_group1"] == "接尾" or (n["pos_group1"] == "数" and last == "数"))
                pr = n["pron"].replace("’", "")
                if glue and words and words[-1][-1] not in ",.?!": words[-1] += pr
                else: words.append(pr)
                last = n["pos_group1"]
        else:                                              # different: say it the way the furigana says
            swaps += 1; last = ""
            words.append("".join(long_vowels(kata(s[1])) if s[2] else kata(s[1]) for s in ours_parts))
        i, pos = j, end
    return words, swaps

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--words", default="", help="range of word numbers to record, e.g. 0-49 (default: all)")
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--dry-run", action="store_true", help="only work out pronunciations and report how many differ from the dictionary")
    a = ap.parse_args()

    import pyopenjtalk
    words = json.load(open(SITE / "tools" / "words.json", encoding="utf-8"))
    if a.words:
        lo, hi = (int(x) for x in a.words.split("-"))
        chosen = [w for w in words if lo <= w["i"] <= hi]
    else:
        chosen = words
    data = {}
    def rows(w):
        b = w["i"] // 50
        if b not in data: data[b] = json.load(open(SITE / "s" / f"{b:02d}.json", encoding="utf-8"))
        return data[b][w["id"]]

    if a.dry_run:
        n = sw = 0
        for w in chosen:
            for r in rows(w):
                ws, s = spoken(r[0], pyopenjtalk.run_frontend); n += 1; sw += bool(s)
        print(f"{n} sentences; {sw} use at least one reading from the furigana instead of the dictionary")
        return

    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    from misaki import ja
    MODELS.mkdir(exist_ok=True)
    for name in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not (MODELS / name).exists():
            print("downloading", name, "..."); urllib.request.urlretrieve(RELEASE + name, MODELS / name)
    kokoro = Kokoro(str(MODELS / "kokoro-v1.0.onnx"), str(MODELS / "voices-v1.0.bin"))
    g2p = ja.JAG2P()
    def phonemes(jp):
        out = []
        for word in spoken(jp, pyopenjtalk.run_frontend)[0]:
            m = re.match(r"^(.*?)([,.?!]*)$", word)
            p = g2p(m.group(1)) if m.group(1) else ""
            out.append((p if isinstance(p, str) else p[0]).replace(" ", "") + m.group(2))
        return " ".join(x for x in out if x)

    done = made = 0; t0 = time.time()
    for w in chosen:
        folder = SITE / "audio" / f"{w['i'] // 50:02d}"; folder.mkdir(parents=True, exist_ok=True)
        for n, r in enumerate(rows(w), 1):
            out = folder / f"{w['i']:04d}-{n:02d}.mp3"
            if out.exists() and out.stat().st_size > 2000: done += 1; continue
            samples, sr = kokoro.create(phonemes(r[0]), voice=MALE if n in MALE_SLOTS else FEMALE, speed=a.speed, is_phonemes=True)
            pad = np.zeros(int(sr * 0.12), dtype=np.float32)   # a breath of silence so clips do not start abruptly
            tmp = out.with_suffix(".part")
            sf.write(str(tmp), np.concatenate([pad, samples.astype(np.float32), pad]), sr, format="MP3")
            tmp.rename(out); made += 1
        if made and w["i"] % 10 == 9:
            rate = (time.time() - t0) / max(made, 1)
            print(f"word {w['i']}: {made} new clips, {rate:.1f}s each", flush=True)
            write_manifest(words)
    write_manifest(words)
    print(f"finished: {made} new clips, {done} already there")

def write_manifest(words):
    have = [w["i"] for w in words
            if all((SITE / "audio" / f"{w['i'] // 50:02d}" / f"{w['i']:04d}-{n:02d}.mp3").exists() for n in range(1, 11))]
    (SITE / "audio" / "manifest.json").write_text(json.dumps({"voices": {"female": FEMALE, "male": MALE}, "words": have}), encoding="utf-8")

if __name__ == "__main__":
    main()
