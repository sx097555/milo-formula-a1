"""Scene-Locked: The Milo Animation Formula.

Writes the scene-locked AI animation formula for Milo the Orange Cat and
the Rain Lantern to /output/entry.txt. Entry: 901 characters.
"""
import os

ENTRY = (
    "SCENE-LOCKED FORMULA for Milo the Orange Cat and the Rain Lantern. "
    "PROMPT: 'Pixar-style 3D, 9:16, 24fps, Milo: orange tabby kitten, big "
    "green eyes, blue knitted scarf, carrying red lantern, [ACTION], "
    "[PLACE], [LIGHT], seed 42, ref Milo.png.' TOOLS: Midjourney stills "
    "(seed 42), Runway Gen-4 motion (locked camera), ElevenLabs voices "
    "('Milo-Warm' mew), DaVinci Resolve single grade. SOUND: rain -18dB, "
    "piano 70 BPM, lantern hum 220Hz, same mix every scene. SCENE 1 Rain "
    "street: Milo alone, lantern unlit, cold grey-blue. SCENE 2 Alley: "
    "puddle reflections, first flicker. SCENE 3 Lantern lights: gold glow, "
    "rain becomes sparks. SCENE 4 Finale: friends share umbrella, warm "
    "light on all faces. CAMERA: eye-level, 35mm, slow push-in every "
    "scene. CHECK: seed, ref, voice ID, grade identical before each "
    "render. RULE: never reword Milo, never change seed, voice, or grade "
    "- only action, place, light change."
)

assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Verify the round-trip: what landed on disk must be exactly the formula.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == ENTRY, "entry.txt content mismatch"
assert written.strip(), "entry must not be blank"

print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")
