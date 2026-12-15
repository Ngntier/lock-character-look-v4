import os

ENTRY = """MIRA VOSS,34,tide-cartographer: oval face,teal eyes,right-brow scar,freckles,copper braid over left shoulder,7-head proportions,ochre coat,indigo scarf,brass compass; palette copper/teal/ochre/indigo.
1 REF SHEET: front/side/3-4,neutral/smile/shock/shout,6 poses,hands,coat open/closed; keep 8 MIRA_REF; never regenerate identity.
2 SHOT: [MIRA_REF+anchors verbatim][action/expression/pose][camera lens/angle/move][lighting][style:35mm muted coastal] NEGATIVE: changed face/hair/outfit/palette,extra fingers,text.
3 CONTINUITY: fixed seed/scene,same face/full/pose refs,LoRA/adapter .65-.8 if supported; lock wardrobe/prop/background,eyeline,direction; cut on action/6-frame morph.
4 SOUND: one licensed/cloned warm-alto voice,coastal lilt,145wpm; dialogue first,time shots to lines,lip-sync; room/sea ambience,music:piano,SFX low.
5 QC: edit,2x upscale,interpolate pans only; frame-check drift,braid side,scar,hands,artifacts,flicker; redo failing 2 anchors; never patch identity."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
