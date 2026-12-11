#!/usr/bin/env python3
"""A lamp, some paper scraps, and a wall that never quite repeats."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import math
import random
import secrets
import shutil
import sys
import time

RAMP = " .,:;ox%#@"
CLEAR = "\x1b[2J\x1b[H"
HOME = "\x1b[H"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"


@dataclass(frozen=True)
class Scrap:
    x: float
    y: float
    sway_x: float
    sway_y: float
    radius_x: float
    radius_y: float
    speed: float
    phase: float
    angle: float
    spin: float
    darkness: float

    def pose(self, tick: float) -> tuple[float, float, float]:
        return (
            self.x + self.sway_x * math.sin(self.speed * tick + self.phase),
            self.y + self.sway_y * math.cos(self.speed * 0.73 * tick + self.phase),
            self.angle + self.spin * tick,
        )


@dataclass(frozen=True)
class Scene:
    seed: int
    lamp_x: float
    lamp_y: float
    flicker_phase: float
    scraps: tuple[Scrap, ...]
    grain: tuple[tuple[float, ...], ...]


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def make_scene(seed: int, width: int, height: int) -> Scene:
    rng = random.Random(seed)
    scraps = tuple(
        Scrap(
            x=rng.uniform(0.12, 0.88),
            y=rng.uniform(0.12, 0.88),
            sway_x=rng.uniform(0.04, 0.19),
            sway_y=rng.uniform(0.03, 0.13),
            radius_x=rng.uniform(0.035, 0.13),
            radius_y=rng.uniform(0.08, 0.23),
            speed=rng.uniform(0.3, 0.75),
            phase=rng.uniform(0, math.tau),
            angle=rng.uniform(0, math.tau),
            spin=rng.uniform(-0.35, 0.35),
            darkness=rng.uniform(0.55, 0.9),
        )
        for _ in range(rng.randint(5, 8))
    )
    grain = tuple(
        tuple(rng.uniform(-0.035, 0.035) for _ in range(width))
        for _ in range(height)
    )
    return Scene(
        seed=seed,
        lamp_x=rng.uniform(0.4, 0.6),
        lamp_y=rng.uniform(0.35, 0.6),
        flicker_phase=rng.uniform(0, math.tau),
        scraps=scraps,
        grain=grain,
    )


def render_pattern(scene: Scene, width: int, height: int, tick: float) -> str:
    poses = [scrap.pose(tick) for scrap in scene.scraps]
    flicker = (
        0.97
        + 0.02 * math.sin(2.3 * tick + scene.flicker_phase)
        + 0.01 * math.sin(5.7 * tick + scene.flicker_phase)
    )
    rows = []

    for y in range(height):
        ny = (y + 0.5) / height
        lamp_dy = (ny - scene.lamp_y) / 0.95
        row = []
        for x in range(width):
            nx = (x + 0.5) / width
            lamp_dx = (nx - scene.lamp_x) / 0.72
            distance = lamp_dx * lamp_dx + lamp_dy * lamp_dy
            light = clamp(1.08 - 0.52 * distance)
            shade = 1.0

            for scrap, (sx, sy, angle) in zip(scene.scraps, poses):
                dx = nx - sx
                dy = ny - sy
                cosine = math.cos(angle)
                sine = math.sin(angle)
                u = (dx * cosine + dy * sine) / scrap.radius_x
                v = (-dx * sine + dy * cosine) / scrap.radius_y
                edge = math.sqrt(u * u + v * v)
                coverage = clamp((1.15 - edge) / 0.35)
                shade *= 1.0 - scrap.darkness * coverage

            brightness = clamp(light * shade * flicker + scene.grain[y][x])
            row.append(RAMP[int(brightness * (len(RAMP) - 1))])
        rows.append("".join(row))

    return "\n".join(rows)


def animate(scene: Scene, width: int, height: int, fps: float, frames: int | None) -> None:
    interval = 1.0 / fps
    started = time.monotonic()
    frame = 0
    sys.stdout.write(CLEAR + HIDE_CURSOR)
    try:
        while frames is None or frame < frames:
            tick = time.monotonic() - started
            label = f"wall-shadow | seed {scene.seed} | Ctrl-C to stop"[:width]
            pattern = render_pattern(scene, width, height, tick)
            sys.stdout.write(HOME + label + "\n\n" + pattern)
            sys.stdout.flush()
            frame += 1
            if frames is None or frame < frames:
                time.sleep(max(0.0, started + frame * interval - time.monotonic()))
    finally:
        sys.stdout.write(SHOW_CURSOR + "\n")
        sys.stdout.flush()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, help="reuse a mobile instead of making a new one")
    parser.add_argument("--width", type=int, help="wall width in characters")
    parser.add_argument("--height", type=int, help="wall height in characters")
    parser.add_argument("--fps", type=float, default=12.0, help="frames per second (default: 12)")
    parser.add_argument("--frames", type=int, help="stop after this many frames")
    args = parser.parse_args()
    if args.width is not None and args.width < 8:
        parser.error("--width must be at least 8")
    if args.height is not None and args.height < 2:
        parser.error("--height must be at least 2")
    if args.fps <= 0:
        parser.error("--fps must be positive")
    if args.frames is not None and args.frames < 1:
        parser.error("--frames must be positive")
    return args


def main() -> None:
    args = parse_args()
    terminal = shutil.get_terminal_size((80, 26))
    width = args.width or max(8, min(100, terminal.columns))
    height = args.height or max(2, min(38, terminal.lines - 3))
    seed = args.seed if args.seed is not None else secrets.randbits(32)
    scene = make_scene(seed, width, height)
    try:
        animate(scene, width, height, args.fps, args.frames)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
