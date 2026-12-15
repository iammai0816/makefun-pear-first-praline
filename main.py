import os

TEXT = """Pear-First Praline: 10-gram kitchen blend

Need a 0.01 g scale, 15 mL glass bottle, fragrance oils/accords per note.
Weigh into the bottle, base first: praline 0.30 g, vanilla 0.25 g, tonka bean 0.15 g, patchouli 0.15 g. Swirl.
Heart next: jasmine 0.30 g, orange blossom 0.25 g, iris 0.20 g. Swirl; iris keeps the florals powdery, not soapy.
Top last: pear 0.25 g, blackcurrant 0.15 g, so it stays bright. Aromatics: 2.00 g.
Add perfumer's alcohol 8.00 g (10.00 g total, 20% strength), cap, shake 30 seconds.
Macerate 14 days dark, shake daily; sniff on paper days 7 and 14.
Too sweet: next batch move 0.05 g from praline to patchouli. One change at a time.
Patch-test on inner elbow for 24 hours before wearing; stop if it itches or reddens.
"""

def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    aromatics = [0.30, 0.25, 0.15, 0.15, 0.30, 0.25, 0.20, 0.25, 0.15]
    assert abs(sum(aromatics) - 2.00) < 1e-9
    assert abs(sum(aromatics) + 8.00 - 10.00) < 1e-9
    for note in ("blackcurrant", "pear", "iris", "jasmine", "orange blossom",
                 "praline", "vanilla", "patchouli", "tonka"):
        assert note in TEXT.lower(), note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    print(TEXT, end="")
    print(f"[{len(TEXT)} chars]")

if __name__ == "__main__":
    main()
