# Deny Everything: The Cat on the Keyboard

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Muspinku/makefun-deny-cat-keyboard-dec17/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/Muspinku/makefun-deny-cat-keyboard-dec17/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

A program that draws one original 1024×1024 picture-book frame: a huge
orange cat caught sitting on a keyboard at 3:47 AM, one paw still planted
on the glowing J-K-L keys, the other raised in a "wasn't me" shrug with
its toe beans to camera, wide innocent eyes and a tiny shocked mouth
staring at the viewer — while the monitor behind it shows the crime:
the boss asked "YOU AWAKE?", the cat replied "ASDFGHJKL;;; QQWW!!",
double-tick SENT, and now "BOSS IS TYPING..." beside a sticky note
that says "NO CATS!". Its striped tail hovers over the red ENTER key.

Every letter is drawn by the program itself from a tiny pixel-glyph set
(no font files), so the spelling is crisp and identical on every machine.

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or a folder you choose
```

Requires Python 3 with Pillow. Deterministic: two runs produce
byte-identical PNGs (about 234 KB, inside the 1 MiB / 1024×1024 gate).
