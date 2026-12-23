import os

TEXT = (
    "Santal-33-inspired kitchen perfume (100 g batch). Weigh into a glass "
    "bottle: perfumer's alcohol 83 g, sandalwood oil 6 g, cedarwood oil 3 g, "
    "iris butter 2 g, ambrox (ambroxide) 2 g, cardamom oil 1.5 g, leather "
    "accord 1 g, papyrus oil 1 g, violet leaf absolute 0.5 g - exactly 100 g. "
    "Warm the alcohol in a water bath (no flame), stir in iris and ambrox "
    "until dissolved, then add the oils, violet last. Cap and shake 1 minute. "
    "Macerate cool and dark 21 days, shaking daily the first week; filter "
    "through a coffee filter into a spray bottle and cure 7 more days. "
    "Patch-test one spray inside the elbow, wait 24 hours, and skip it if "
    "skin itches or reddens. Keep from eyes and flames."
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 1000
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
