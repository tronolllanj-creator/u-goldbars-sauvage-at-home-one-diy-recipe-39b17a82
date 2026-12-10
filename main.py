import os

recipe = """DIY Sauvage Style Extrait (5ml @ 20%):
Notes: Calabrian Bergamot, Sichuan Pepper, Lavender, Star Anise, Ambroxan, Vanilla.

Formula (Concentrate):
- Ambroxan: 0.35g (Base)
- Vanilla extract (pure): 0.10ml (Base)
- Sichuan Pepper EO: 0.10ml (Heart)
- Lavender EO: 0.15ml (Heart)
- Star Anise EO: 0.05ml (Heart)
- Calabrian Bergamot EO: 0.25ml (Top)
Total concentrate: 1.00g (~1.0ml).

Maceration & Dilution:
Add concentrate to a dark glass bottle. Pour in 4.0ml of perfumer's alcohol (95% Ethanol) to reach a 20% concentration. Seal tightly and swirl. Rest (macerate) in a cool, dark drawer for 3 weeks, swirling weekly to blend.

Safety:
Work in a well-ventilated space away from flames. Keep 95% alcohol away from ignition sources. Do a 24-hour inner elbow skin patch test before full wear to check for irritation. Store your finished bottle upright away from direct sunlight and heat."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(recipe)

# Entry point: run as a script.
if __name__ == "__main__":
    main()
