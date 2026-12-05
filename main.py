import os

ENTRY = (
    "$47,600 at the Dec 6 close. The $41,541 low held twice, RSI 12.7 and "
    "$3.7B of liquidations flushed the longs, so forced selling is spent. "
    "Crowded weekend shorts cover into thin liquidity, retracing a third of "
    "the $18,101 flush. Wrong if a daily close breaks $41,541."
)


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = out_dir + "/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
