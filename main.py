import os

ENTRY = """SAME-FACE FORMULA (lock 3, change 1)
CHARACTER LOCK (paste verbatim every time): "Mara Voss, 34, oval face, left eyebrow scar, one silver streak in black bob, amber eyes, small mole under right lip"
STYLE LOCK: "35mm film photo, muted teal-and-amber grade, shallow depth of field, no retouching"
LIGHT LOCK: "soft window light from camera-left, 3200K practicals, gentle shadow falloff"
TEMPLATE: [CHARACTER LOCK], [STYLE LOCK], [LIGHT LOCK], wearing [OUTFIT], [ACTION] in [PLACE], [MOOD], eye-level, 4:5 --seed 417
3 SCENES, SAME MARA:
1. ...wearing a yellow raincoat, laughing under a leaking awning in Lisbon, joyful
2. ...wearing a navy suit, presenting to a boardroom in Jakarta, calm
3. ...wearing a wool sweater, holding soup in a snowy cabin, tired but warm
DRIFT CHECKLIST: scar on LEFT brow? silver streak present? mole under RIGHT lip? amber eyes, same bob length? light still from left, teal-amber grade? Any "no" = regenerate with seed 417, change only [PLACE]."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
