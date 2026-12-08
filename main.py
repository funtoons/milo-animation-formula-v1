"""Scene-Locked: The Milo Animation Formula.

Deterministic, stdlib-only. Writes the 995-character formula (gate:
1-1000 characters) to /output/entry.txt. Same bytes on every run.
"""

import os

ENTRY = """MILO LOCK verbatim every prompt:"small orange tabby,head:body 1:2,cream muzzle/chest/paws,3 forehead stripes,green eyes,striped tail cream tip,teal collar+brass bell;never redesign"
SOUND LOCK:rain -24dB,lantern hum 220Hz -30dB(+6 glow),felt piano D 72bpm,no speech,mew S3/S6,-14LUFS
VISUAL:#1B2A4A/#F28C28/#FFD98A,moonlight left,lantern key right,35mm shallow DOF,painterly 3D,wet reflections
TEMPLATE:[LOCK]+[VISUAL]+"[SCENE][ACTION],camera[CAMERA]" Neg:extra limbs,morph stripes,new collar,text,dry,daylight,humans
CHAIN:Flux 4-view sheet+lantern ref seed4217>first/last frames 16:9 1920x1080>Kling img2vid 5s 24fps CFG7 motion.35 char-ref.9,chain last>next first>Topaz 2x denoise.2>grade>DAW locks.QC reject stripe/eye/collar drift,rain stop,hum shift;regen seed4217
S1 rainy cobbles,leaves awning,dolly-in S2 follows gutter to alley,track-left S3 nudges unlit lantern,static close S4 gold flicker,circles,orbit S5 rain eases,puddle glow,crane-up S6 curls by glowing lantern,bell glints,hold"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
