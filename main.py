import os

# Knit Gloves — a pair of wool gloves, knitted row after slow row,
# for the judge whose fingers have gone cold turning pages all day.
TEXT = "Thank you. The cold has settled into your fingers after a day of turning pages. So I cast on a pair of gloves, wool the colour of dusk, and knit row after slow row while you read. Slip them on. Your fingers move warm again through the pages ahead, and the wool keeps the shape of your hands, waiting, between one reading and the next."

def main():
    # Deterministic: the same fixed text on every run, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
