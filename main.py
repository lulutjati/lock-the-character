import os

TEXT = """LOCK THE CHARACTER, LOCK THE LOOK
1) REFERENCE SHEET: front/side/back + 6 expressions on white; paste anchors verbatim every prompt: face, hair, outfit, palette hex, proportions (e.g. "Pip: round face, teal bob, mustard hoodie #E8A812, 3-head chibi"). Train LoRA/adapter if supported; else attach sheet as reference per shot.
2) SHOT TEMPLATE: "[anchors], [action+expression], [camera: close/medium/wide, lens, move], [lighting], [style], 16:9" NEGATIVE: "different face, outfit change, extra fingers, morphing, text, watermark".
3) CONTINUITY: same seed family; wardrobe/props/background bible; shot N last frame = N+1 first; cut on action.
4) SOUND: one cloned voice, pitch/pace locked; dialogue timed to beats; lip-sync per line; ambience bed; music ducked -12dB under speech; SFX on visible action only.
5) FINISH: denoise, deflicker, upscale 2x, interpolate 24fps, export H.264 CRF16.
FIX: drift=re-anchor, less motion; flicker=deflicker+seed lock; sync off=re-time, regen mouth only."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
