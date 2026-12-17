"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Toasted-Rice Vanilla Coffee Room Scent, 2:1 Simmer, 90 Minutes
Room only, never skin. Dry-toast 20 g long-grain rice 3 minutes until golden, then add 1200 ml water, 60 g cracked coffee beans, 30 g vanilla sugar, 25 g dark brown sugar, 2 g salt, and one 3 g cinnamon stick. Coffee to vanilla sugar at 2:1 keeps roast and vanilla level, neither leading; toasted rice bridges them with warm nuttiness, brown sugar adds caramel depth.
Simmer near 85 C for 90 minutes, never boiling; top up 200 ml hot water every 30 minutes. Checkpoint, minute 30: if coffee bites first, stir in 10 g vanilla sugar; if sweetness leads, add 10 g cracked beans. Rest uncovered 10 minutes off heat. Final scent: glossy vanilla through toasted coffee over rice-caramel, a quiet hotel lounge after last orders."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
