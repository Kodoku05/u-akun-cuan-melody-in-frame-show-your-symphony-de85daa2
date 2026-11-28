# u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2
[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/Kodoku05/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/Kodoku05/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

A framed concert programme for SYMPHONY Prelude Melody No. 466, also Prelude Pass #466.
Its eight notes are **E5, C5, C4, A4, D4, D4, A5, A5**, with rhythms of
**1, 1, 1/2, 1, 1, 1, 1/2, 1/2 beats**. Cream paper, navy typography,
gold framing, eight annotated cells, and a pentatonic contour celebrate the melody.

## Run it

```sh
python3 main.py
```

The program uses only the Python standard library and writes a deterministic
1024x1024 RGB `entry.png` into `/output`. To choose a different directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The pixel helpers, bitmap alphabet, and PNG encoder are implemented in `main.py`.
No network access, randomness, clock, external fonts, or image libraries are used.
