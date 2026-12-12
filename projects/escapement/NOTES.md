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

## Later shift (2026-12-11)

Leaned the teeth. The tooth spine now tilts forward as it leaves the body
(`lean = pitch * 0.35`), so it reads as a sawtooth instead of straight spikes.

Traded the single rod-and-bob for a proper two-pallet anchor. The pivot sits
above the wheel; two arms reach down to pallets (`=`) just off the rim at the
3 and 9 o'clock positions, facing inward. Dropped the swing from 0.5 to 0.3 so
the anchor rocks instead of flailing. Each beat the wheel steps one tooth and
the anchor tips the other way; tick/tock still alternates clean.

Checked it with `--teeth 12 --frames 4`. Both pallets stay near the rim and the
rock reads as lock-unlock, not a pendulum wobble. Good enough for tonight.

## Next

- The teeth lean, the anchor has both pallets. Next: a real pendulum that
  swings on a sine and steps the wheel at each crossing, instead of the anchor
  being driven by the beat.
- Maybe bring the pallets in so they visibly kiss a tooth on the way past,
  rather than sitting a char off the rim.

## Parts left over

The aspect-corrected wheel raster (a filled disc with radial teeth) is a
reusable scrap now. Drop it in the parts bin.
