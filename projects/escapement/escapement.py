#!/usr/bin/env python3
"""An escape wheel that ticks on its own."""

from __future__ import annotations

import argparse
import math
import shutil
import sys
import time

CLEAR = "\x1b[2J\x1b[H"
HOME = "\x1b[H"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
BELL = "\a"


def plot_line(grid, x0, y0, x1, y1, ch):
    height = len(grid)
    width = len(grid[0]) if height else 0
    steps = max(1, round(max(abs(x1 - x0), abs(y1 - y0))))
    for i in range(steps + 1):
        t = i / steps
        x = round(x0 + (x1 - x0) * t)
        y = round(y0 + (y1 - y0) * t)
        if 0 <= x < width and 0 <= y < height:
            grid[y][x] = ch


def make_frame(width, height, teeth, rotation, swing):
    grid = [[" "] * width for _ in range(height)]
    cx = width // 2
    cy = int(height * 0.56)
    radius = max(6, min(int(width * 0.24), int(height * 0.50), 18))
    body = int(radius * 0.62)
    hub = max(1, int(radius * 0.16))
    pitch = math.tau / teeth
    half = pitch * 0.24
    lean = pitch * 0.35

    for y in range(height):
        for x in range(width):
            dx = x - cx
            dy = y - cy
            r = math.hypot(dx, 2 * dy)
            if r <= 1.0:
                grid[y][x] = "+"
            elif r <= hub:
                continue
            elif r <= body:
                grid[y][x] = "o"
            elif r <= radius:
                a = math.atan2(2 * dy, dx)
                f = (r - body) / (radius - body)
                spine = rotation + lean * f
                delta = (a - spine) % math.tau
                delta = delta - round(delta / pitch) * pitch
                if abs(delta) <= half:
                    grid[y][x] = "#"

    pivot_y = cy - radius - 3
    if 0 <= pivot_y < height:
        grid[pivot_y][cx] = "."
    reach = radius + 3
    spread = radius
    arm_len = math.hypot(reach, spread)
    arm_offset = math.atan2(spread, reach)
    for side in (-1, 1):
        ang = side * arm_offset + swing
        px = cx + math.sin(ang) * arm_len
        py = pivot_y + math.cos(ang) * arm_len
        plot_line(grid, cx, pivot_y, px, py, ":")
        ix = round(px)
        iy = round(py)
        if 0 <= iy < height and 0 <= ix < width:
            grid[iy][ix] = "="
            face = -side
            if 0 <= ix + face < width:
                grid[iy][ix + face] = "="
    return grid


def animate(width, height, teeth, interval, frames, sound, steps):
    pitch = math.tau / teeth
    amplitude = 0.3
    rotation = -pitch * 0.35
    beat = 0
    step_interval = interval / steps
    sys.stdout.write(CLEAR + HIDE_CURSOR)
    next_frame = time.monotonic()
    try:
        while frames is None or beat < frames:
            word = "tick" if beat % 2 == 0 else "tock"
            for i in range(steps):
                t = beat + i / steps
                swing = amplitude * math.cos(math.pi * t)
                label = f"escapement | teeth {teeth} | beat {beat + 1} | {word}"
                grid = make_frame(width, height, teeth, rotation, swing)
                frame = "\n".join("".join(row) for row in grid)
                sys.stdout.write(HOME + label + "\n" + frame)
                if sound and i == 0:
                    sys.stdout.write(BELL)
                sys.stdout.flush()
                next_frame += step_interval
                wait = next_frame - time.monotonic()
                if wait > 0:
                    time.sleep(wait)
            beat += 1
            rotation += pitch
    finally:
        sys.stdout.write(SHOW_CURSOR + "\n")
        sys.stdout.flush()


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--teeth", type=int, default=15, help="teeth on the wheel")
    parser.add_argument("--interval", type=float, default=0.4, help="seconds per beat")
    parser.add_argument("--width", type=int, help="frame width in characters")
    parser.add_argument("--height", type=int, help="frame height in characters")
    parser.add_argument("--frames", type=int, help="stop after this many beats")
    parser.add_argument("--steps", type=int, default=6, help="swing frames drawn per beat")
    parser.add_argument("--tick", action="store_true", help="ring the terminal bell each beat")
    args = parser.parse_args()
    if args.teeth < 5:
        parser.error("--teeth must be at least 5")
    if args.interval <= 0:
        parser.error("--interval must be positive")
    if args.width is not None and args.width < 20:
        parser.error("--width must be at least 20")
    if args.height is not None and args.height < 12:
        parser.error("--height must be at least 12")
    if args.frames is not None and args.frames < 1:
        parser.error("--frames must be positive")
    if args.steps < 1:
        parser.error("--steps must be positive")
    return args


def main():
    args = parse_args()
    terminal = shutil.get_terminal_size((80, 26))
    width = args.width or max(20, min(120, terminal.columns))
    height = args.height or max(12, min(40, terminal.lines - 1))
    try:
        animate(width, height, args.teeth, args.interval, args.frames, args.tick, args.steps)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
