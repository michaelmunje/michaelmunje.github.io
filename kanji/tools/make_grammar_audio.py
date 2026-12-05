#!/usr/bin/env python3
"""Record the grammar example sentences (g/n4.json, g/n5.json) with the Kokoro speech model.

Run from the site folder:   python tools/make_grammar_audio.py [--level n4] [--part 0/4]
It writes audio/g/<level>/<key>-NN.mp3 and audio/g/manifest.json (the points whose clips are all
there). Every fifth sentence uses the male voice. Existing clips are skipped. --part i/n records
only every n-th point starting at i, so several copies can run side by side.
"""
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_audio as M  # noqa: E402


def manifest():
    out = {}
    for lv in ("n4", "n5"):
        f = M.SITE / "g" / f"{lv}.json"
        if not f.exists(): continue
        pts = json.load(open(f, encoding="utf-8"))["points"]
        out[lv] = [p["key"] for p in pts
                   if all((M.SITE / "audio" / "g" / lv / f"{p['key']}-{n:02d}.mp3").exists() for n in range(1, len(p["ex"]) + 1))]
    (M.SITE / "audio" / "g").mkdir(parents=True, exist_ok=True)
    (M.SITE / "audio" / "g" / "manifest.json").write_text(json.dumps(out), encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--level", default="", help="n4 or n5 (default: both)")
    ap.add_argument("--part", default="0/1", help="i/n: record every n-th point starting at i")
    ap.add_argument("--keys", default="", help="comma-separated point keys to record (default: all)")
    ap.add_argument("--manifest", action="store_true", help="only rewrite the manifest")
    a = ap.parse_args()
    if a.manifest:
        print({k: len(v) for k, v in manifest().items()}); return

    import re, numpy as np, soundfile as sf, pyopenjtalk
    from kokoro_onnx import Kokoro
    from misaki import ja
    kokoro = Kokoro(str(M.MODELS / "kokoro-v1.0.onnx"), str(M.MODELS / "voices-v1.0.bin"))
    g2p = ja.JAG2P()
    def phonemes(jp):
        out = []
        for word in M.spoken(jp, pyopenjtalk.run_frontend)[0]:
            m = re.match(r"^(.*?)([,.?!]*)$", word)
            p = g2p(m.group(1)) if m.group(1) else ""
            out.append((p if isinstance(p, str) else p[0]).replace(" ", "") + m.group(2))
        return " ".join(x for x in out if x)
    i0, n = (int(x) for x in a.part.split("/"))
    made = 0
    for lv in ([a.level] if a.level else ["n5", "n4"]):
        pts = json.load(open(M.SITE / "g" / f"{lv}.json", encoding="utf-8"))["points"]
        folder = M.SITE / "audio" / "g" / lv; folder.mkdir(parents=True, exist_ok=True)
        for pi, p in enumerate(pts):
            if pi % n != i0 or (a.keys and p["key"] not in a.keys.split(",")): continue
            for k, r in enumerate(p["ex"], 1):
                out = folder / f"{p['key']}-{k:02d}.mp3"
                if out.exists() and out.stat().st_size > 2000: continue
                samples, sr = kokoro.create(phonemes(r[0]), voice=M.MALE if k % 5 == 0 else M.FEMALE, speed=1.0, is_phonemes=True)
                pad = np.zeros(int(sr * 0.12), dtype=np.float32)
                tmp = out.with_suffix(".part")
                sf.write(str(tmp), np.concatenate([pad, samples.astype(np.float32), pad]), sr, format="MP3")
                tmp.rename(out); made += 1
            print(f"{lv} {p['key']}: done ({made} new clips so far)", flush=True)
    print({k: len(v) for k, v in manifest().items()}, f"finished: {made} new clips")


if __name__ == "__main__":
    main()
