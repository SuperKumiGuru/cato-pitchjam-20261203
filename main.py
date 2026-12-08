# Pitch Jam entry: "Last Run's Guard", a heist game where your previous run becomes the guard.
import os

ENTRY = (
    "Name: Last Run's Guard\n"
    "Hook: Your last heist's route returns as the guard.\n"
    "Core loop: Grab gems in a grid vault, exit before a 30s alarm.\n"
    "Why replay: Each run becomes the next guard; outwit yourself."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
