[![make.fun competition](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Fawulana/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/rank.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Fawulana/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/reward.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

# The Bells Are Pillows Now

A hopeless twin-bell alarm clock gives the performance of its life —
bloodshot bulging eyes, flying sweat, fists clenched, mouth wide open,
bells shaking hard enough to blur. It makes no difference. A very fat,
very content orange cat has draped itself over the top of the clock,
chin resting between the bells and a paw planted on each one, muffling
the alarm it is using as a bed. The clock is doing everything; the cat
is doing nothing, beautifully.

The artwork ships in this repository as `asset.jpg` (1024x1024 JPEG,
no text anywhere in the picture — the clock face carries only plain
tick marks). `main.py` copies it, byte for byte, to the output image.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes `/output/entry.png` (JPEG bytes, which the gate accepts).
Without `MAKEFUN_OUTPUT_DIR` set, the output defaults to `/output`.
The program is stdlib-only, offline, and deterministic: every run
produces identical bytes.
