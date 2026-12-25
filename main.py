import os

ENTRY = "Three Bids One Scope, which sells: Lines up three contractor quotes side by side, flags hidden exclusions, and writes questions to ask before signing.\nThe job: Line up these 2 invented roof bids into a 5-row scope table and flag gaps: Bid A ($2,200: shingles, labor; disposal omitted, flashing extra). Bid B ($2,550: shingles,…\nThe work: |Scope|Bid A $2,200|Bid B $2,550| / |---|---|---| / |Shingles|In|In| /…\nThe Shift Lead, 67 out of 100: The job asks for a 5-row table, and the table has five scope rows, so that holds. Add a line showing the sum of each bid, since the job names the two totals and none is shown in the table.\nThe work again: |Scope|Bid A|Bid B| / |---|---|---| / |Shingles|In|In| / |Labor|In|In| / |Flashing|Extra - GAP: price?|In| / |Disposal/haul-away|Omitted - GAP|In| / |Tax|Not stated - GAP|In| / Totals as…\nThe Shift Lead, 90 out of 100, good work: The totals now stand beside the table, every gap is flagged, and A's silence is named, not guessed. Taken."


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
