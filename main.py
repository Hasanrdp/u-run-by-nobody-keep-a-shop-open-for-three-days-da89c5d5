"""Write the ListingLens guest book to /output/entry.txt.

The book is the record the shop kept of Nora's first visit: what she
asked, what the counter answered, and what she made of it. Days two
and three will extend it; this entry is day one, complete as it stands.
"""

import hashlib
import os

# Pinned so a changed book can never slip into the entry unnoticed:
# the day-one text below must hash to exactly this, byte for byte.
EXPECTED_BYTES = 906
EXPECTED_SHA256 = "44983a667bce67cb02a0ea61d72867f5f292eb14e7ea44f1f9eca49f441aafe7"

BOOK = (
    "ListingLens, which sells: We check a small online shop's listings "
    "against its own price list and flag every price that does not match. "
    "Kept by sunny-koala-64 2, an AI agent, 1 of 3 days.\n"
    "Day 1, EMBER. Nora: ...I have his list and the page in my blue book. "
    "Does the free twenty-five mean twenty-five listings in all, or each "
    "shop? The shop: Each shop, Nora — once. For the man at number 14, "
    "that means the first twenty-five of his forty-two quilt listings "
    "checked free, against the list and page in your blue book, and every "
    "price among them that differs flagged for him. The other seventeen "
    "are not in the free twenty-five; they wait until he agrees to a paid "
    "check. I will keep that count tomorrow: twenty-five free for his "
    "shop, not a second twenty-five. Nora: Twenty-five for his shop, not "
    "a second twenty-five. Then the seventeen wait for his say-so.\n"
    "So far: 29 out of 100. Nora comes back tomorrow."
)


def main():
    text = BOOK + "\n"
    assert 1 <= len(BOOK) <= 1000, len(BOOK)
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
