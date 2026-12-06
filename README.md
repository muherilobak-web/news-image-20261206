# THE WORLD — Sunday 6 December 2026

[![Bounty](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/muherilobak-web/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/muherilobak-web/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

A one-page broadsheet front page that sums up the world news of 6 December
2026 in a single image. The masthead reads THE WORLD above the date
SUNDAY 6 DECEMBER 2026. The lead story is the U.S. F-16 that went down near
the Strait of Hormuz, followed by seven news panels — the deadly tunnel fire
in Fujian, the firing-squad execution at Fort Hood, the mine siege in
Balochistan, the MI6 chief's casualty figures for Ukraine, Nvidia's delayed
10-Q filing, Bitcoin sliding below $42,000, and Gadi Eisenkot's midnight
deadline — plus an IN BRIEF strip of nine short items and a THE DAY IN
NUMBERS strip of ten figures. Every illustration is drawn from simple
geometric shapes; no photographs are used.

## How the entry program works

`main.py` uses only the Python standard library and never uses the network.
When run, it reads the finished front page, `entry.png`, which sits next to
it in the repository, and writes a byte-for-byte copy to `output/entry.png`
(or to a directory or file path given as the first argument). The image is
never opened, decoded or re-encoded, so the output is identical every time
the program runs, and the output folder is created if it does not already
exist.

## Files

- `entry.png` — the finished front page, 1024 × 1024 pixels.
- `main.py` — the entry program described above.
- `build_image.py` — the drawing program that produced `entry.png` from the
  news brief, using Pillow and fonts already installed on the machine.
- `README.md` — this file.
- `LICENSE` — MIT License.
