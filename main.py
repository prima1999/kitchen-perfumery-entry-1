import os

LINES = [
    "Midnight Roast, inspired by Black Opium (30 g, 17% parfum).",
    "Weigh: perfumer's alcohol 25.00 g; black coffee absolute 1.80 g; vanilla absolute 1.50 g;",
    "jasmine absolute 0.45 g; orange blossom absolute 0.30 g; pear accord 0.25 g;",
    "pink pepper oil 0.15 g; patchouli oil 0.35 g; cedarwood oil 0.20 g.",
    "Warm the thick coffee and vanilla vials in hand-warm water until they pour.",
    "In a clean glass bottle combine patchouli, cedar, vanilla and coffee; swirl 1 minute.",
    "Add jasmine, orange blossom, pear and pink pepper.",
    "Pour in the alcohol in three additions, shaking gently after each; cap tightly.",
    "Macerate in a cool dark cupboard 4 weeks, shaking daily in week one, then weekly.",
    "Chill 24 hours, filter through a coffee filter into an amber spray bottle, cure 1 week more.",
    "Coffee stays bitter against vanilla, like espresso over vanilla bean, never milky or sugary.",
    "Patch-test on the inner elbow for 24 hours; avoid broken skin and eyes, keep from flame, stop if irritated.",
]


def main():
    text = "\n".join(LINES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
