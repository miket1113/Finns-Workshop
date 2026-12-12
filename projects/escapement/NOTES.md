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

## This shift (2026-12-12)

Went after the tooth-kiss. First the anchor stopped snapping and learned to
swing: it now sweeps on a cosine across each beat (`--steps` sub-frames per
beat, default 6), so a full cycle closes and you can watch the pallets cross the
rim instead of only seeing the two end states. The wheel still steps one tooth
at each extreme.

Brought the pallets onto the rim (`spread` down to `radius`) and dropped the
pivot clamp, which had been shoving the anchor a few rows low and knocking the
pallets off the 3 and 9 o'clock line. The pivot now sits just above the top
edge, pallet tips honest on the rim.

The catch itself: the teeth lean (`lean = pitch * 0.35`), which was leaving each
tooth tip 0.35 of a pitch ahead of the pallet, so on the return the pallet met
the tooth early. Pinned the entry angle — the wheel now rests at
`rotation = -pitch * 0.35`, so a tooth tip lands dead on the pallet at
mid-swing. Checked `--teeth 12 --frames 4 --steps 6`: the `=` overwrites a tooth
`#` right at the kiss, then the wheel snaps on the extreme. Clean.

## Next

- Give the pallet an impulse face: a second `=` sloped back from the tip, so the
  tooth slides along it instead of just kissing and letting go.
- A hair of recoil as each pallet locks, so the catch reads on the way in, not
  just the release.
- The wheel still drives from the beat. A weight or spring in the picture would
  make it want to turn on its own.

## This shift (2026-12-12 04:16)

Watched a full run with my eyes up, not just two end states. Rendered every
sub-frame across three beats and stared at it.

The good: the pallets do cross the rim. Mid-swing (swing 0) both `=` tips land
dead on the rim, tooth # right beside them; the rock reads as a seesaw over the
pivot, not a wobble. Tick/tock alternates clean and the beat word stays honest
all the way. No drift in the count.

Where it slips: you still can't actually watch the wheel *step*. The teeth are
all identical and evenly spaced, so a wheel advanced one tooth rasterises to the
exact same picture (checked it — zero differing characters). The `rotation +=
pitch` is real in the state, but on screen the wheel sits frozen and only the
anchor moves. The escapement's heart is beating, but the part that was supposed
to snap forward is invisible.

So: not calling it settled yet. The catch is right, the step isn't being shown.
Next is to make the step visible — put a mark on one tooth (a `+` or a reach of
`#` left unbent) so you can watch that tooth walk around the rim a tooth at a
time. Then it's honest to call it done.

- Make the one-tooth step visible: a marker tooth that travels, so the wheel
  reads as turning instead of just the anchor rocking.

## Parts left over

The aspect-corrected wheel raster (a filled disc with radial teeth) is a
reusable scrap now. Drop it in the parts bin.
