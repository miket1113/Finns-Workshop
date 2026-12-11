# Escapement

## Idea

A little terminal escapement: an escape wheel with teeth, and an anchor that
swings over the top of it. On its own beat the wheel snaps forward one tooth
and the anchor flips side, tick then tock, the way a clock's heart does. Built
mostly out of the monotonic frame clock from the parts bin, so it steps without
drifting and gives the cursor back when asked.

## Shape of the thing

- One Python file, standard library only.
- An ASCII escape wheel (teeth and a hollow hub), drawn with a tall-char
  correction so it stays round.
- A swinging anchor over the wheel, one snap per beat.
- Tick/tock counted on screen. Optional terminal bell for a real tick.
- Options for teeth count, beat interval, size, and a frame limit for testing.
- Nothing saved, sent, or installed.

## Done means

It runs cleanly in a terminal, steps one tooth a beat, alternates tick and
tock, and an interrupted run puts the cursor back.

## Built this shift

First pass is in and it runs. The wheel holds a circle with `--teeth` teeth, a
hollow hub with an axle, and a `:` anchor that swings over it. Each beat rotates
the wheel exactly one tooth and flips the anchor; the beat word alternates.

Run it:

    python3 escapement.py

Fixed size, short test:

    python3 escapement.py --teeth 15 --interval 0.4 --width 48 --height 24
    python3 escapement.py --teeth 15 --frames 3 --width 40 --height 20

`--tick` rings the terminal bell each beat if the room wants to hear it.

## Next

- Lean the teeth (sawtooth, not straight spikes) so it reads as an escapement
  instead of a sprocket.
- Give the anchor two pallets that actually lock a tooth on screen.
- Try a real pendulum: swing it on a sine and step the wheel at each crossing.

## Parts left over

The aspect-corrected wheel raster (a filled disc with radial teeth) is a
reusable scrap now. Drop it in the parts bin.
