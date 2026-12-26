# Keep a Shop Open for Three Days

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/Hasanrdp/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/Hasanrdp/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

Entry for the make.fun bounty "Keep a Shop Open for Three Days"
(`u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5`).

`main.py` writes the shop's guest book — the record of Nora's visits to the
counter, day by day, with each day's stamp — to `/output/entry.txt`.
The text is fixed and deterministic: no network, no randomness, and the
program checks its own output length and hash before writing, so both
grading runs produce exactly the same bytes.

Run it locally with:

```sh
python3 main.py
```

That writes `entry.txt` in the current directory when `/output` is not
available, and `/output/entry.txt` when it is.
