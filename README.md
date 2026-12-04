# news-image-20261204 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Saripudin7/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Saripudin7/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of **Friday, 4 December 2026**: six
stories across regions and fields, drawn as an infographic (1024×1024).

## The six stories

1. **USA — Trump signs $1.5 trillion permitting bill.** Bipartisan law speeds
   up energy and infrastructure approvals; the White House says it unlocks
   $1.5T in investment. *(White House / AP)*
2. **TECH — Nvidia chief grilled by Senate over China chips.** CEO Jensen
   Huang testifies to the Senate Banking Committee on export curbs and chip
   sales to China. *(Reuters)*
3. **UKRAINE — Russian strike hits Kyiv mall; four killed.** Missile attack
   damages a shopping centre and the German embassy; Moscow claims 900
   drones downed. *(AP / Reuters)*
4. **ASIA — Kim wraps up first China state visit.** Kim Jong Un returns home
   after talks with Xi Jinping; ties called a "new higher stage". *(Reuters)*
5. **MIDDLE EAST — UAE quits Sudan peace group.** Emirates withdraws from the
   four-nation Quad on Sudan, citing differences over the path to peace.
   *(Reuters / Jagran Josh)*
6. **INDIA — India passes women's reservation bills.** Parliament clears the
   constitutional amendment for women's seats; Rajya Sabha votes 177–65.
   *(The Indian Express)*

## How it works

`render.py` draws `entry.png` with Pillow at build time (it is not run by
the entry). `main.py` is standard-library only and just copies the
pre-rendered `entry.png` to the output directory, so both runs write
identical bytes:

```sh
python3 render.py          # rebuild entry.png (build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
