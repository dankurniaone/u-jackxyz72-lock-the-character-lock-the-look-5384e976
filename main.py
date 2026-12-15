import os

TEXT = (
    "NEVER RECAST THE ACTOR. CHANGE ONLY THE SET. "
    "Paste this lock verbatim every prompt: "
    "'[Name], [age], [face shape], [skin tone], [hair: colour, length, part side], "
    "[one permanent mark + side], [eye colour], [build], wearing [signature outfit + colours].' "
    "Then ONE scene line: 'Now: [place], [action], [light], [camera distance].' "
    "Attach 3 references in order: face front, face 3/4, full body in signature outfit. "
    "Tell the model: 'Image 1 identity, 2 angle, 3 wardrobe. Copy the person, not the pose.' "
    "Example: 'Mara Voss, 34, square jaw, warm brown skin, black bob parted left, "
    "mole under right eye, amber eyes, athletic build, wearing a rust-red coat over a cream turtleneck.' "
    "Scene: 'Now: rainy market, buying oranges, dawn light, medium shot.' "
    "Audit: mole side, hair part, coat colour, age, face shape. "
    "One mismatch = reject, rerun same prompt. "
    "Never fix drift with adjectives; adjectives recast her. "
    "The lock is the actor; the scene is her only door."
)


def main():
    assert 1 <= len(TEXT) <= 1000 and "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
