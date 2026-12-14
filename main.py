import os

ENTRY = """1)Sheet:front/3-4/profile/back,6 faces(neutral,joy,fear,anger,shock,sleepy),3 poses,grey bg,seed4217.Anchors:Pippa,9,round face,3 L-cheek freckles,teal bob,blunt fringe,amber eyes,4.5-head,mustard coat#E8A812,red scarf,navy shorts,white boots,satchel.LoRA 20 crops(pippa9,w.8)or sheet ref always.
2)Prompt:'[anchors verbatim]+[action]+[place/props]+[cam WS/MS/CU,angle,move]+[light time+dir]+[2D cel,bold outline,flat colour]' Neg:'outfit/hair swap,extra fingers,morph,blur,text'.Seed4217+shot#;wardrobe/props/bg lock;end-frame N=start-ref N+1,cut on action.
3)Voice:1 TTS preset,girl9,bright,lisp,150wpm,pitch+2,stable.65;lines first,<=12w,0.3s gaps.Lip-sync to wave,check p/b/m.Amb.-28dB,music-20 duck-6 under voice,SFX on contact;mix-14LUFS,-1dBTP.
4)Reject drift/flicker/limbs(vs sheet):motion.4,ref-w.9,seed+1.Denoise>upscale2x1080p>12-24fps interpolate.Export H264 16Mbps,AAC320k.
5)Fix:drift>profile ref;colour>hex;lips late>audio-80ms;flicker>seed+denoise;voice>same preset,never re-clone."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
