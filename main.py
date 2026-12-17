#!/usr/bin/env python3
"""Deny Everything: a cat caught on the keyboard, drawn with Pillow.

One 1024x1024 picture-book frame: a huge orange cat sits squarely on a
keyboard at 3:47 AM, one paw still planted on glowing keys, the other
raised in a "wasn't me" shrug, wide innocent eyes staring at the viewer,
while the monitor behind it shows the gibberish it just sent the boss.
All lettering comes from a tiny stroke/pixel glyph set defined below, so
the render is identical on every machine and needs no font files.
"""
import os

from PIL import Image, ImageDraw

S = 2                      # supersample factor, downscaled at the end
W = H = 1024
INK = (43, 27, 18)         # warm near-black outline
NAVY = (18, 27, 52)
SCREEN = (13, 58, 74)
SCREEN2 = (19, 92, 104)
CREAM = (255, 243, 214)
ORANGE = (244, 141, 44)
ORANGE_D = (214, 102, 26)
ORANGE_L = (255, 183, 92)
PINK = (244, 130, 145)
GREEN = (37, 211, 102)
YELLOW = (255, 209, 64)
RED = (232, 64, 64)
KEY = (238, 240, 246)
KEY_D = (178, 186, 205)


def sc(box):
    return tuple(v * S for v in box)


def ellipse(d, box, fill, outline=INK, width=7):
    d.ellipse(sc(box), fill=fill, outline=outline, width=width * S)


def rrect(d, box, radius, fill, outline=INK, width=6):
    d.rounded_rectangle(sc(box), radius=radius * S, fill=fill,
                        outline=outline, width=width * S)


def poly(d, pts, fill, outline=INK, width=7):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    if outline:
        d.line([(x * S, y * S) for x, y in pts + pts[:1]],
               fill=outline, width=width * S, joint="curve")


def line(d, pts, fill=INK, width=7):
    d.line([(x * S, y * S) for x, y in pts], fill=fill,
           width=width * S, joint="curve")


# --- tiny 5x7 pixel glyphs (only the characters the picture uses) ---
GLYPH = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010",
    "X": "10001 01010 00100 00100 00100 01010 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111",
    "3": "11111 00010 00100 00010 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00010 01100",
    "?": "01110 10001 00001 00110 00100 00000 00100",
    "!": "00100 00100 00100 00100 00100 00000 00100",
    ";": "00000 00100 00100 00000 00100 00100 01000",
    ":": "00000 00100 00100 00000 00100 00100 00000",
    ".": "00000 00000 00000 00000 00000 00000 00100",
    "'": "00100 00100 01000 00000 00000 00000 00000",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


def text_w(txt, px):
    return len(txt) * 6 * px - px


def draw_text(d, x, y, txt, px, fill):
    """Pixel text with top-left at (x, y); px = size of one pixel."""
    for i, ch in enumerate(txt.upper()):
        rows = GLYPH.get(ch, GLYPH[" "]).split()
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == "1":
                    bx = x + i * 6 * px + rx * px
                    by = y + ry * px
                    d.rectangle(sc((bx, by, bx + px, by + px)), fill=fill)


def draw_text_c(d, cx, y, txt, px, fill):
    draw_text(d, cx - text_w(txt, px) // 2, y, txt, px, fill)


def check(d, x, y, size, fill):
    """A chat 'seen' tick."""
    line(d, [(x, y + size * 0.55), (x + size * 0.38, y + size),
             (x + size, y)], fill=fill, width=max(3, size // 6))


def monitor(d):
    # room wall + screen glow spilling over everything
    d.rectangle(sc((0, 0, W, H)), fill=NAVY)
    for gx, gy, gr in [(512, 330, 560), (512, 330, 440)]:
        ellipse(d, (gx - gr, gy - gr, gx + gr, gy + gr),
                fill=(24, 44, 78), outline=None, width=1)
    # monitor bezel and glowing screen
    rrect(d, (26, 22, 998, 648), 34, (16, 20, 34), width=6)
    rrect(d, (52, 48, 972, 622), 24, SCREEN, outline=None, width=1)
    for i in range(28):  # soft vertical glow gradient on the screen
        t = i / 27
        col = tuple(int(SCREEN[k] + (SCREEN2[k] - SCREEN[k]) * t)
                    for k in range(3))
        d.rectangle(sc((56, 52 + i * 20, 968, 72 + i * 20)), fill=col)
    # chat header: who the gibberish went to, and when
    d.rectangle(sc((52, 48, 972, 112)), fill=(10, 42, 54))
    for i, col in enumerate([RED, YELLOW, GREEN]):
        ellipse(d, (76 + i * 40, 68, 104 + i * 40, 96), col, width=4)
    ellipse(d, (216, 58, 262, 104), RED, width=4)
    draw_text_c(d, 239, 70, "B", 4, CREAM)
    draw_text(d, 278, 66, "BOSS", 6, CREAM)
    draw_text(d, 744, 66, "3:47 AM", 5, YELLOW)
    # the boss's innocent question, top-left
    rrect(d, (84, 132, 452, 204), 26, CREAM, width=5)
    poly(d, [(120, 200), (104, 232), (158, 202)], CREAM, width=5)
    draw_text(d, 116, 152, "YOU AWAKE?", 5, INK)
    # THE crime: one huge sent bubble of paw-typed gibberish, kept
    # fully above the ears so every letter survives at thumbnail size
    rrect(d, (306, 204, 944, 340), 30, GREEN, width=6)
    poly(d, [(888, 334), (916, 370), (828, 338)], GREEN, width=6)
    draw_text_c(d, 625, 222, "ASDFGHJKL;;;", 8, (8, 46, 30))
    draw_text(d, 516, 282, "QQWW!!", 5, (8, 46, 30))
    check(d, 716, 280, 32, (8, 90, 140))
    check(d, 740, 280, 32, (8, 90, 140))
    draw_text(d, 788, 284, "SENT", 5, (8, 46, 30))
    # dread on the left edge, clear of the cat: the boss is replying
    rrect(d, (44, 392, 268, 482), 24, CREAM, width=5)
    draw_text_c(d, 150, 406, "BOSS IS", 4, RED)
    draw_text_c(d, 150, 440, "TYPING...", 4, RED)
    # sticky note on the right of the screen: the rule he just broke
    poly(d, [(830, 448), (954, 432), (962, 556), (838, 572)],
         YELLOW, width=5)
    d.rectangle(sc((872, 424, 922, 448)), fill=(255, 240, 180))
    draw_text_c(d, 896, 466, "NO", 6, INK)
    draw_text_c(d, 896, 514, "CATS!", 4, RED)


def keyboard(d):
    # desk slab, then a keyboard the cat is sitting ON, front rows clear
    d.rectangle(sc((0, 800, W, H)), fill=(52, 36, 58))
    poly(d, [(6, 806), (1018, 806), (1024, 1024), (0, 1024)],
         (38, 42, 64), width=6)
    rows = ["1234567890", "QWERTYUIOP", "ASDFGHJKL;"]
    for r, letters in enumerate(rows):
        y = 816 + r * 44
        kw = 92
        x0 = (W - kw * len(letters) + 12) // 2
        for c, ch in enumerate(letters):
            x = x0 + c * kw
            pressed = (r == 2 and ch in "JKL")
            drop = 9 if pressed else 0
            fill = YELLOW if pressed else KEY
            rrect(d, (x, y + drop, x + kw - 12, y + 36 + drop), 9,
                  fill, width=4)
            draw_text_c(d, x + (kw - 12) // 2, y + 8 + drop, ch, 3,
                        INK if not pressed else (150, 60, 0))
    # bottom row: SHIFT, the letter keys, and the ENTER the tail hits
    rrect(d, (18, 948, 210, 988), 10, KEY_D, width=4)
    draw_text_c(d, 114, 956, "SHIFT", 4, INK)
    for c, ch in enumerate("ZXCVBNM"):
        x = 228 + c * 80
        pressed = ch == "M"
        rrect(d, (x, 948 + (7 if pressed else 0), x + 68,
                  988 + (7 if pressed else 0)), 9,
              YELLOW if pressed else KEY, width=4)
        draw_text_c(d, x + 34, 958 + (7 if pressed else 0), ch, 3, INK)
    rrect(d, (806, 948, 1006, 988), 10, RED, width=5)
    draw_text_c(d, 888, 956, "ENTER", 4, CREAM)
    rrect(d, (312, 994, 712, 1020), 10, KEY, width=4)


def paw_pads(d, cx, cy, r, flip=1):
    """Toe beans facing the viewer: the universal 'wasn't me' paw."""
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), CREAM, width=7)
    ellipse(d, (cx - r * 0.42, cy - r * 0.05, cx + r * 0.42,
                cy + r * 0.62), PINK, width=4)
    for dx, dy in [(-0.62, -0.52), (-0.22, -0.72), (0.22, -0.72),
                   (0.62, -0.52)]:
        ellipse(d, (cx + dx * r - r * 0.17, cy + dy * r - r * 0.2,
                    cx + dx * r + r * 0.17, cy + dy * r + r * 0.2),
                PINK, width=4)


def cat(d):
    # tail sneaking round the right side, tip hovering over ENTER;
    # ringed stripes keep it from reading as a second arm
    line(d, [(736, 830), (876, 848), (944, 896), (922, 950)],
         fill=ORANGE, width=44)
    for tx, ty in [(820, 838), (884, 862), (926, 904)]:
        line(d, [(tx - 8, ty - 20), (tx + 10, ty + 20)],
             fill=ORANGE_D, width=15)
    ellipse(d, (908, 906, 972, 968), ORANGE_L, width=6)
    line(d, [(920, 924), (960, 952)], fill=ORANGE_D, width=9)
    # body squatting on the keyboard, belly spilling over the keys
    ellipse(d, (252, 618, 772, 936), ORANGE, width=8)
    ellipse(d, (368, 716, 656, 930), CREAM, width=5)
    for sx in (322, 372, 652, 702):  # tabby stripes on the flanks
        line(d, [(sx, 700), (sx + (14 if sx < 512 else -14), 776)],
             fill=ORANGE_D, width=13)
    # raised left arm + shrug paw, pads to camera: pure denial
    line(d, [(318, 742), (196, 648)], fill=ORANGE, width=74)
    paw_pads(d, 168, 612, 76)
    # ears: left one up, right one folded flat in guilty alarm
    poly(d, [(300, 428), (252, 292), (452, 330)], ORANGE, width=8)
    poly(d, [(322, 396), (292, 332), (410, 348)], PINK, width=4)
    poly(d, [(640, 322), (836, 386), (724, 452)], ORANGE, width=8)
    poly(d, [(668, 352), (782, 392), (716, 426)], PINK, width=4)
    # the huge head: this face IS the joke, so it owns the frame
    ellipse(d, (238, 318, 786, 768), ORANGE, width=9)
    ellipse(d, (356, 566, 668, 756), CREAM, width=5)      # muzzle
    for sx, sy in [(430, 352), (512, 338), (594, 352)]:   # forehead stripes
        line(d, [(sx, sy), (sx, sy + 52)], fill=ORANGE_D, width=14)
    for sx, sy, ex in [(268, 560, 330), (756, 560, 694),
                       (282, 636, 340), (742, 636, 684)]:
        line(d, [(sx, sy), (ex, sy + 16)], fill=ORANGE_D, width=12)
    # enormous innocent eyes, pupils slid sideways toward the viewer
    for cx in (402, 622):
        ellipse(d, (cx - 82, 438, cx + 82, 622), (255, 255, 255), width=7)
        # iris + pupil slid up-left: the sideways guilty glance
        ellipse(d, (cx - 68, 466, cx + 24, 594), (38, 92, 52), width=5)
        ellipse(d, (cx - 46, 486, cx + 2, 580), (10, 10, 14), width=3)
        ellipse(d, (cx - 56, 476, cx - 26, 512), (255, 255, 255),
                outline=None, width=1)
        ellipse(d, (cx - 2, 544, cx + 18, 568), (255, 255, 255),
                outline=None, width=1)
    # raised, slanted brows: caught, pleading, denying everything
    line(d, [(322, 448), (452, 410)], fill=INK, width=15)
    line(d, [(702, 448), (572, 410)], fill=INK, width=15)
    # tiny pink nose + small round "o" mouth of fake shock
    poly(d, [(484, 618), (540, 618), (512, 650)], PINK, width=5)
    ellipse(d, (488, 662, 536, 714), (120, 40, 44), width=6)
    ellipse(d, (500, 688, 524, 710), PINK, outline=None, width=1)
    # whiskers fanned wide, cheeks flushed
    for y0, y1 in [(616, 596), (646, 646), (676, 696)]:
        line(d, [(372, y0), (196, y1)], fill=CREAM, width=6)
        line(d, [(652, y0), (828, y1)], fill=CREAM, width=6)
    ellipse(d, (292, 626, 356, 664), (248, 160, 140), outline=None, width=1)
    ellipse(d, (668, 626, 732, 664), (248, 160, 140), outline=None, width=1)
    # sweat drops flying: he KNOWS
    for cx, cy in [(214, 514), (812, 612)]:
        poly(d, [(cx, cy - 34), (cx - 20, cy + 16), (cx + 20, cy + 16)],
             (120, 210, 250), width=5)
        ellipse(d, (cx - 20, cy - 2, cx + 20, cy + 34),
                (120, 210, 250), width=5)
    # right arm reaching down, paw STILL planted on the glowing keys
    line(d, [(668, 756), (700, 884)], fill=ORANGE, width=84)
    # top of the paw, orange like the arm, toes splayed on J K L
    ellipse(d, (612, 858, 796, 954), ORANGE, width=8)
    for dx in (-56, 0, 56):
        ellipse(d, (704 + dx - 30, 892, 704 + dx + 30, 950),
                ORANGE_L, width=5)
    # impact starburst where the paw lands: caught mid-press
    for cx, cy in [(596, 908)]:
        for dx, dy in [(-34, -20), (0, -40), (34, -20), (-40, 14),
                       (40, 14)]:
            line(d, [(cx, cy), (cx + dx, cy + dy)], fill=YELLOW, width=9)


def main():
    img = Image.new("RGB", (W * S, H * S), NAVY)
    d = ImageDraw.Draw(img)
    monitor(d)
    keyboard(d)
    cat(d)
    img = img.resize((W, H), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
