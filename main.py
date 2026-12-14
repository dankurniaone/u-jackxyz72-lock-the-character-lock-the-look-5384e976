#!/usr/bin/env python3
"""Lock the Character, Lock the Look - round 2 formula."""
import os

ENTRY = """LOCKED CHARACTER - swap only [NAME]+[LOOK].
1 REF: [NAME] ([LOOK]) front/side/back + 6 expressions, flat light; save REF.png. Anchors verbatim every shot, never paraphrased: face, hair, outfit, palette hex, proportions, signature prop.
2 SHOT: "[anchors], [action], [wide/medium/close, lens, move], [lighting], [style], seed 42, ref REF.png, weight 0.8". Negative: new face, extra fingers, outfit change, text, watermark.
3 CONTINUITY: same seed/ref/weight; wardrobe, prop, bg locked unless script says; last frame shot N = first of N+1; 4 takes/shot, keep takes matching REF at thumbnail.
4 SOUND: clone one voice (age, accent, 150 wpm, pitch), reuse always; max 12 words/shot; lip-sync to voice first, ambience -18dB, music -24dB, SFX on beats.
5 QC: upscale 2x, 24->48fps pans only, deflicker; fix morphs by regenerating, never painting; export 1080x1920 12Mbps.
FIX: face drift->raise weight, cut motion; outfit swap->outfit anchor first; voice shift->same clone/settings; flicker->lower cfg."""


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry outside 1-1000 char gate"
    assert ENTRY.strip() and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
