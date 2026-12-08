"""Milo Animation Formula entry writer.

Writes the scene-locked animation formula to /output/entry.txt.
Python standard library only. No network, no files outside this repo.
"""

import os

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 1000

# LOCK: the character and prop description pasted verbatim in every prompt.
# One fixed wording stops the cat drifting between shots.
LOCK = (
    "LOCK, paste verbatim in every prompt: "
    "Milo, small orange tabby, green eyes, cream belly, red scarf, round ears. "
    "Rain Lantern, warm amber paper lantern, steady glow."
)

# TEMPLATE: the prompt formula every scene prompt follows.
TEMPLATE = (
    "TEMPLATE: LOCK + scene action + camera + light + sound. "
    "Fixed seed, soft 3D, warm amber on wet blue-grey streets, 24fps, 16:9."
)

# SCENES: the story beats, each one built from the same TEMPLATE.
SCENES = (
    "SCENES: 1 rainy street, Milo finds the lantern. "
    "2 lantern lights, rain eases. "
    "3 glow spreads, Milo smiles. "
    "4 lantern carried home, streets bright."
)

# SOUND: one sound bed carried scene to scene, so the rain and the hum
# stay consistent from the first frame to the last.
SOUND = (
    "SOUND: same rain loop low, lantern hum one note, soft piano, "
    "no dialogue, one mix for all scenes."
)

# WORKFLOW: the steps a stranger follows, in order, with the lock frozen
# after scene 1 so later scenes cannot drift.
WORKFLOW = (
    "WORKFLOW: write LOCK once, make scene 1, freeze seed and LOCK, "
    "review stills, fix drift, render, grade with one LUT, "
    "check the sound bed, export."
)

# TOOLS: the chain and its settings, concrete enough to follow.
TOOLS = (
    "TOOLS: image model for keyframes, video model for motion, "
    "editor for grade and sound, loudness check on export."
)

# CAMERA: the camera language stays coherent from the first frame
# to the last, so the look does not jump between scenes.
CAMERA = (
    "CAMERA: eye-level wide on the street, close on Milo, "
    "slow push-in on the glow."
)

# CHECK: the drift check before any render, so a changed scarf or eye
# colour is caught while it is still cheap to fix.
CHECK = (
    "CHECK: stills side by side, scarf and eyes match before render."
)

TITLE = "MILO SCENE-LOCK FORMULA"


def build_entry() -> str:
    """Assemble the formula text in fixed order."""
    parts = [TITLE, LOCK, TEMPLATE, SCENES, SOUND, CAMERA, CHECK, WORKFLOW, TOOLS]
    return "\n".join(parts) + "\n"


def main() -> None:
    text = build_entry()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry is %d chars, gate needs 1 to %d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is blank")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(text)))


if __name__ == "__main__":
    main()
