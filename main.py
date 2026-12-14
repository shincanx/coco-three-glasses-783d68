import os

TEXT = """Three Shot Glasses Before the Bottle
Build each layer alone in a shot glass first:
TOP: 6 drops Sicilian orange oil + 4 bergamot.
HEART: 5 May rose, 4 jasmine, 3 lychee fragrance oil.
BASE: 4 patchouli, 2 vetiver, 3 vanilla, 4 white musk oil.
Dip a paper strip in each, wait a minute, sniff top-heart-base. Fix it now: too sharp, +1 vanilla in the base; too sweet, +2 bergamot on top; flat heart, +2 lychee; muddy base, +1 vetiver.
Happy? Pour base, heart, top into a 10ml spray bottle, add 7ml perfumer's alcohol (or vodka) + 1ml distilled water, shake.
Rest overnight in the dark, shake again. Patch-test inner elbow, wait a day; avoid broken skin, eyes and flame; stop if it itches.
Swaps: lychee->pear, May rose->rose geranium, white musk->ambrette seed oil.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
