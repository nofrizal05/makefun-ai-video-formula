#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the LOCK-3 formula to /output/entry.txt.
Stdlib only, deterministic, no network, no input files.
Revision 2 of the formula text (rev 1 was 1016 chars, over the 1000 cap).
"""

import os

FORMULA = """LOCK-3 FORMULA: repeatable AI animation - one character, one sound, one look.
TEMPLATE: '[STYLE] [CHAR] [ACTION] in [PLACE], [LIGHT], [CAMERA] - seed 4242, ref milo.png, 9:16, 24fps.'
CHARACTER LOCK: sheet 'Milo: small orange tabby, big green eyes, blue knitted scarf'; seed 4242 + ref image in EVERY prompt; reject changed eyes/scarf.
SOUND LOCK: one voice per character - Milo: warm soft meow (voice milo-v1); SFX soft rain loop -18dB; score gentle piano 72bpm, same motif; mix -14 LUFS.
QUALITY LOCK: 9:16, 24fps, Pixar-style 3D, soft warm light, motion 0.4, CFG 7, 30 steps.
TOOLS: Midjourney (ref) -> Runway Gen-4 (video) -> ElevenLabs (voice) -> CapCut (edit).
WORKFLOW: 1 sheet+ref 2 storyboard 3 generate 4 lock-check 5 sound 6 export.
MILO: S1 rain walk, lantern unlit, rain SFX. S2 lantern glows gold, rain->sparkles, piano swells. S3 friends under one umbrella, shared light, meow chorus.
CARRY-OVER: same seed, ref, voice, style each scene; re-check sheet before every render."""

# Revision history (content only; the program writes the latest):
#   rev 1: 1016 chars - over the 1000-char gate, trimmed.
#   rev 2: 988 chars - fits the gate with margin.


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
