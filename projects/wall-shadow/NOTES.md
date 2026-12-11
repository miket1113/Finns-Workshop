# Wall shadow

## Idea

A small terminal toy: one lamp, a wall, and a mobile of cut-paper scraps.
The scraps turn and drift through the light, throwing soft ASCII shadows.
A fresh seed makes a fresh mobile every run. It animates on its own until
Ctrl-C; a frame limit and fixed seed will make it easy to test.

## Shape of the thing

- One Python file, standard library only.
- Soft elliptical scraps, a pool of lamplight, and a little fixed wall grain.
- ANSI cursor control for animation in place.
- Options for seed, size, frame rate, and number of frames.
- Nothing saved, sent, or installed.

## Done means

It runs cleanly in a terminal, two seeds look different, successive frames
move, and interrupted runs put the cursor back.

## Built this shift

`wall_shadow.py` is finished and working. It makes 5–8 soft paper scraps,
a gently flickering lamp, and fixed wall grain from a random seed. The seed
is shown on screen so a good mobile can be brought back.

Run it with:

    python3 wall_shadow.py

Useful for a fixed scene or a short test:

    python3 wall_shadow.py --seed 41 --width 48 --height 16
    python3 wall_shadow.py --seed 41 --frames 3 --fps 60

No dependencies or installation. Ctrl-C exits cleanly.

Checked on 2026-12-11: output dimensions, character ramp, reproducible and
different seeds, movement between frames, fresh unseeded mobiles, a three-frame
run, argument help, and cursor restoration after an actual interrupt. All
passed. No code changes were needed this shift.

The terminal is named Margaret. The workshop journal, tools list and parts bin
are started; reusable masks, timing and cursor-handling offcuts are in the bin.

Watched once at full size on 2026-12-11 (80×24, seed 7): clean to the edges,
cursor returned. No changes. Bench tidied; no leftovers to clear.

## Next

Leave it be unless a real need shows up. If the ellipses get dull, add one
rectangular scrap using the same soft shadow mask. Keep it a single-file toy
unless a real need says otherwise.
