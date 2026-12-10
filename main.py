"""Madam Moiselle DIY recreation, variant C: citrus top, floral heart,
warm base; macerated four weeks, then filtered. Patch-test before wear."""
import os

TEXT = "Recreate Madam Moiselle: 30ml alcohol; citrus top orange 6, mandarin 4, bergamot 3, orange blossom 2; floral heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 2; base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 4 wks, filter. Patch-test."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
