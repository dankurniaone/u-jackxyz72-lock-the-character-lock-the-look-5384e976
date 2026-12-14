import os

ENTRY = """1)Sheet:front/3-4/profile/back same-h,6faces neu/joy/fear/mad/shock/sleep,hands/boots,grey bg.Anchors:Pippa,9,round face,3 L-cheek freckles,teal bob#0E7C86,blunt fringe,amber eyes,4.5-head,mustard coat#E8A812,red scarf#D64541,navy shorts,white boots,satchel.LoRA20 cap.crops(pippa9,w.8)/ref.9.
2)16:9,5s,24fps,CFG6:'[anchors verbatim]+[1action]+[place/props]+[WS/MS/CU,angle,slow push/pan]+[light time/dir]+[2D cel,bold outline,flat]'Neg:'outfit/hair swap,extra fingers,morph,text'.Seed4217+shot#;lock outfit/props/bg,log shots;end=start next,match/J-cut.
3)Voice:1 TTS preset,girl9,lisp,150wpm,pitch+2,stable.65;lines first,<=12w,0.3s gaps.Lip-sync wave,check p/b/m.Amb loop/xfade-28dB,music90bpm-20 duck-6,SFX frame-hit,room verb;mix-14LUFS,-1dBTP.
4)QC q12f vs sheet/hex;reject drift/flicker/limbs/hands:motion.4,ref.9,seed+1.Fix:drift>profile,colour>hex,bg>locked plate,style>cel ref,lips>-80ms,voice>preset.Denoise>2x upscale1080p>12-24fps interp,edge-check;export Rec709 H264 16Mbps,AAC320k."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
