"""Mock judge: reusable AI-video formula keeping one character identical
across scenes — character sheet, identity anchors, scene template,
continuity rules, and constant voice; 1-1000 chars.
Revised after mock-judging: added age to the anchors and an explicit
copy-verbatim/never-paraphrase rule; failures regenerate, never patch in edit.
Second mock-judge pass: anchors, scene template, continuity check, and
constant voice all retained — no step dropped for length."""

from pathlib import Path

ENTRY = "1) Character sheet first: front/side/back + close-up on plain background. Lock identity anchors: face shape, eyes, hairstyle/color, skin tone, age, body proportions, signature outfit, color palette, one prop — copy verbatim, never paraphrase. 2) Reuse same reference image every scene; same seed and LoRA/character adapter if supported; never redesign wardrobe mid-video. 3) Scene template: '[ANCHORS verbatim], wearing [LOCKED OUTFIT], [ACTION] in [LOCATION], [CAMERA: shot size, lens, movement], [LIGHTING], [STYLE], consistent character design. Negative: different face, changed hair/outfit, extra fingers, morphing.' 4) Continuity-check each shot vs sheet: face, hair, outfit, palette, proportions; regenerate failures, don't patch in edit. 5) Voice: one cloned/selected voice, fixed pitch, pace, accent, mic distance; record all lines in one session."
MAX_CHARS = 1000


def write_entry() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"ENTRY length {len(ENTRY)} outside 1..{MAX_CHARS}")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
