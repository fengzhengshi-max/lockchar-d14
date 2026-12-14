"""Lock-the-character formula for make.fun bounty
u-jackxyz72-lock-the-character-lock-the-look-5384e976.

Design choices: the whole recipe must fit in 1000 characters, so it is
built as five numbered, checkable steps plus a fix list. An invented
character (Pippa Vale) serves as the worked example: her identity
anchors are written once, verbatim, because paraphrasing anchors is
the main cause of face/outfit drift. Every step carries a numeric
default (reference strength, shot length, ducking levels, loudness,
codec settings) so a beginner can copy it unchanged and an expert can
tune one knob at a time. Sound is recorded before animation so
lip-sync follows the voice instead of chasing it. The QC step ends
in concrete export settings (yuv420p, CRF, LUFS) for a polished,
phone-safe finish. Swap the anchors, keep the structure: that is
what makes the formula reusable for any original character.
"""

import os

FORMULA = """LOCK THE LOOK—Pippa Vale (swap anchors, keep steps)
1 SHEET front/side/back/3-4+6 expressions, plain bg. Verbatim in every prompt: "Pippa Vale,9,round freckled face,amber bob,teal bow,mustard raincoat,red boots,4-head proportions,flat 2D ink,#F2B705/#0E7C7B/#C0392B."
2 SHOT [anchors]+[1 action]+[locked 35mm,eye-level]+[soft noon]+[style token]; negative:"no redesign,extra fingers,text,watermark,morphing clothes." 3-5s/shot.
3 CONTINUITY same seed family; sheet=image-ref .65-.8; LoRA/adapter if supported; lock wardrobe/props/bg; end frame=next start; match-cut pose/prop.
4 SOUND voice card(age,pitch,accent,150wpm,3 ref lines),same voice seed; record first,animate to it; phoneme lip-sync,comma pauses; room tone -30dB,music ducked -18dB,SFX on contact.
5 QC upscale 2x,interpolate 24fps,deflicker,fix hands/eyes per frame; export 1080x1920/16:9,H.264 yuv420p CRF18,AAC 192k,-14 LUFS.
FIX drift:↑ref,shorten shot; voice wobble:re-time; flicker:lock seed/light; morph:repeat outfit,↓motion."""


def main() -> None:
    assert len(FORMULA) <= 1000, f"formula too long: {len(FORMULA)} chars"
    print(FORMULA)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(FORMULA + "\n")
    except OSError:
        pass  # printing is the deliverable; /output is best-effort


if __name__ == "__main__":
    main()
