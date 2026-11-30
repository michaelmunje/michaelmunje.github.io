#!/usr/bin/env python3
"""Record each word on its own (for the Recall cards) with the Kokoro speech model.

Run from the site folder:   python tools/make_word_audio.py [--words 0-99]
It writes audio/w/WWWW.mp3 (word number) in the female voice, spoken as "<word>, です." The model
garbles a word-final き / し / に when nothing follows it (自由席 comes out as "jiyuusekya"), so each
word is followed by a short pause and です. Readings come from the furigana in tools/words.json, the
same way make_audio.py reads the sentences. Existing clips are skipped unless --force is given.
"""
import argparse, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_audio as M  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--words", default="", help="range of word numbers, e.g. 0-99 (default: all)")
    ap.add_argument("--force", action="store_true", help="re-record clips that already exist")
    a = ap.parse_args()

    import numpy as np, soundfile as sf, pyopenjtalk
    from kokoro_onnx import Kokoro
    from misaki import ja
    words = json.load(open(M.SITE / "tools" / "words.json", encoding="utf-8"))
    if a.words:
        lo, hi = (int(x) for x in a.words.split("-"))
        words = [w for w in words if lo <= w["i"] <= hi]
    kokoro = Kokoro(str(M.MODELS / "kokoro-v1.0.onnx"), str(M.MODELS / "voices-v1.0.bin"))
    g2p = ja.JAG2P()
    out_dir = M.SITE / "audio" / "w"
    out_dir.mkdir(parents=True, exist_ok=True)
    made = 0
    for w in words:
        out = out_dir / f"{w['i']:04d}.mp3"
        if out.exists() and out.stat().st_size > 1000 and not a.force:
            continue
        text = w["word"].replace("〜", "").replace("～", "").replace("／", "、")
        parts = []
        for word in M.spoken(text, pyopenjtalk.run_frontend)[0]:
            m = re.match(r"^(.*?)([,.?!]*)$", word)
            p = g2p(m.group(1)) if m.group(1) else ""
            parts.append((p if isinstance(p, str) else p[0]).replace(" ", "") + m.group(2))
        phon = " ".join(x for x in parts if x).rstrip(",.?!") + ", desɯ."
        samples, sr = kokoro.create(phon, voice=M.FEMALE, speed=1.0, is_phonemes=True)
        samples = samples.astype(np.float32)
        loud = np.where(np.abs(samples) > np.abs(samples).max() * 0.02)[0]
        samples = samples[loud[0]:loud[-1] + int(sr * 0.05)]   # trim the model's own leading / trailing silence
        pad = np.zeros(int(sr * 0.08), dtype=np.float32)
        tmp = out.with_suffix(".part")
        sf.write(str(tmp), np.concatenate([pad, samples.astype(np.float32), pad]), sr, format="MP3")
        tmp.rename(out)
        made += 1
    print(f"finished: {made} new word clips")


if __name__ == "__main__":
    main()
