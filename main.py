"""Best AI Video Formula for Animation — Lock Character, Sound & Quality: one-line entry for make.fun.

The program writes exactly one line - a compact repeatable AI animation formula locking Milo's character, sound and look across scenes. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 868 UTF-8 characters, inside the 1-1000 gate.
"""
import os

LINE = 'FORMULA: [CHARACTER] Milo, small orange tabby, big green eyes, blue knitted scarf — same character sheet + seed 42 + reference image in every prompt. [TEMPLATE] Pixar-style 3D, 9:16, 24fps, soft warm light: {scene}, Milo {action}, {mood}, rain {state}. [WORKFLOW] 1) lock sheet, seed, voice 2) storyboard 3 scenes 3) generate per scene 4) check Milo frame to frame 5) regenerate drifted shots. [TOOLS] Kling image-to-video + ElevenLabs (one warm Milo meow voice) + CapCut. [SOUND] soft rain bed, gentle piano, same meow; one music track throughout. [QUALITY] 9:16, 24fps, locked palette, motion 0.4-0.5, no cuts inside a scene. [MILO SCENES] S1 walks alone, lantern unlit, drizzle. S2 lantern glows gold, rain turns to sparkles. S3 shares light with friends under one big umbrella. [CARRY] seed 42, reference image, voice ID and palette travel with every scene prompt.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
