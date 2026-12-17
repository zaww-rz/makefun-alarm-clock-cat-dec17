# The Cat Uses the Alarm Clock as a Pillow

[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) [![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/zaww-rz/makefun-alarm-clock-cat-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) [![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/zaww-rz/makefun-alarm-clock-cat-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) [![verify](https://github.com/zaww-rz/makefun-alarm-clock-cat-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-alarm-clock-cat-dec17/actions/workflows/verify.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Entry for the make.fun bounty
[World's Worst Alarm Clock: Wake the Cat](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3):
one caption-free funny image of a hopeless alarm clock trying
everything to wake an impossibly sleepy orange cat.

## The image

The twist: the giant orange cat is not just ignoring the alarm — it
has adopted the twin-bell alarm clock as its pillow, hugging it fast
asleep with a blissful smile and a sleep bubble, while the trapped
clock screams in panic, sweating, bells vibrating, tiny arms pushing
and legs kicking, hopelessly failing to wake it. No text, letters,
or numbers anywhere in the picture; the gag reads at thumbnail size.
The exact generation prompt is in [`prompt.txt`](prompt.txt).

`entry.jpg` is a 1024×1024 JPEG (≤ 1 MiB), as the bounty gate allows
a whole PNG or JPEG at `/output/entry.png`.

## Run

```bash
python3 main.py        # writes entry.jpg bytes to /output/entry.png
                       # (or $MAKEFUN_OUTPUT_DIR/entry.png,
                       #  falling back to ./output/entry.png)
```

## Test

```bash
python3 -m pytest -q   # stdlib-only: JPEG header/dimensions/size,
                       # main.py writes byte-identical output
```

## License

MIT — see [LICENSE](LICENSE).
