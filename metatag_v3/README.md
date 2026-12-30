# Metatag v3: a particle that keeps its life

29 December 2026. The design is the owner's: a particle carries an identity "like a memory bank", the universe is played frame by frame, and every particle
belongs to one whole. Version 2 ([`metatag_v2_behcs.py`](../metatag_v2_behcs.py)) stays as it is; this is a new system beside it.

**In one sentence:** the tags carry *who* a particle is and *everything that happened to it*; an exact quantum engine carries *what state the whole world is in*;
and the world can be built again from the tags alone.

## What a life looks like

    BIRTH|D1=667af3f687f16229|kind=electron|place=#010203|D16=…|D28=NONE
    LIFE |D1=667af3f687f16229|D2=H |side=1|D3=NONE            |D7=OWN   |D16=c832adc27071d671|D20=001|D28=6092928e462d259a
    LIFE |D1=667af3f687f16229|D2=CX|side=1|D3=0f96e37b0341b9cf|D7=SHARED|D16=e2c3a1f623746170|D20=002|D28=c832adc27071d671

| Slot | Meaning |
|---|---|
| D1 | birth name, never changes |
| D2, D3 | what happened in this frame, and with whom |
| D7 | `OWN`: the particle has a state of its own. `SHARED`: it is tied to others, and only the whole has a state |
| D16, D28 | PID in this frame, and the PID it came from |
| D20, D29 | frame, version of the engine |

Every frame is sealed with a hash that contains the hash of the frame before. The full file of a small world is [LIVES.hbp](LIVES.hbp).

## The eleven predictions

They were committed [before any program existed](PREDICTIONS.md) (commit a535404). All eleven held. All numbers are whole numbers or exact roots; nothing is rounded.

| No. | Question | Result |
|---|---|---|
| 1 | Are strangers tied? (never met, not even through others) | exactly 0, in all nine pairs of directions, for 112 pairs in 60 random worlds |
| 2 | Bell test, every tag fixed at birth | at most 2, in all 16 ways |
| 3 | Bell test, exact engine | 2√2 (S² = 8) |
| 4 | Can one side see what the other side chose? | no, always exactly 1/2 |
| 5 | Two ways, no memory: chance at the dark place | 0 |
| 6 | All lives written down **outside** the world | still 0: two lives arrive with opposite arrows and cancel |
| 7 | One note about the way **inside** the world | 1/2 |
| 8 | The note inside is erased before the ways meet | 0 again |
| 9 | n faint notes inside | squared visibility 1, 1/2, 1/4, … 1/64 |
| 10 | Identical twins at a half mirror leave by different sides | bosons 0, fermions 1; with names **inside** the world 1/2 for both |
| 11 | 40 frames forward, 40 frames back | the birth state exactly; the chain of notes keeps all 80 frames |

**A change after the first run.** The first run found prediction 1 true for every pair of strangers, but only 14 of the pairs that *had* met were tied, and the
program asks for more than 20, so that the zeros are not zeros of an empty test. The random worlds were given more forks (`H`) and a few more frames. The question
and the expected answer did not change.

## What this says about the idea

1. **A particle can have a full memory, if the memory is kept outside the world.** Writing the lives down changes no result (6). The same note kept inside changes
   the world (7), a faint note changes it a little (9), and erasing it brings the old result back (8).
2. **A name inside the world would be seen.** Identical particles behave differently from particles with names (10). Real photons and electrons show the
   behaviour of the nameless ones. So a birth name must belong to the ledger, not to the particle's physics.
3. **The tag of one particle is not enough.** With tags fixed at birth the Bell score stops at 2 (2); nature and this engine reach 2√2 (3). What two tied particles
   have is a property of the whole. That is what `SHARED` means.
4. **Tied means: they met.** In version 2, `entangle()` gives any two particles with opposite spin the value 1.0, also strangers. Here strangers get exactly 0 (1).

Numbers 2 to 10 are textbook quantum mechanics (Bell, Tsirelson, Hong–Ou–Mandel, which-way experiments). They are not new physics, and they do not show that nature
keeps such a ledger. They show that this ledger is **compatible** with quantum mechanics when it is kept outside, and where it stops being compatible.

## How it is checked

The three methods share only the arithmetic in [ring.py](ring.py). For a measurement with up to 12 forks, including the measurement rotations, all three must agree exactly. Beyond that limit the frame and backward methods must agree.

| Method | How |
|---|---|
| [`frames.py`](methods/frames.py) | the whole state is carried from frame to frame |
| [`lives.py`](methods/lives.py) | no state: every single life is followed from birth to end, and the arrows of all lives are added |
| [`backward.py`](methods/backward.py) | no state and no life: the question is carried from the last frame back to the birth |

[`check_lives.py`](check_lives.py) is the outside reader. It shares no line with the other programs, has its own arithmetic, checks every chain, **plays the world again
from the tags alone**, and compares the state in every frame.

[`test_v3.py`](test_v3.py) attacks all of it: 45 of 45 changed letters and 45 of 45 missing lines are caught; six forgeries by somebody who makes every seal right again are
caught, because the replayed world does not fit; six damaged engines are caught because the methods disagree. The first version of the reader missed two changed letters
(both in the line of the seal itself); that is repaired.

The reader checks record types, frame numbers, exact `OWN` and `SHARED` values, and a consistent engine version. An empty history fails. A final newline is optional.
The long-circuit test compares the writer and reader after 41 repetitions of H then T on one particle and a further CX with the second particle.
The version field identifies the frame engine. Its consistency within a history does not establish the origin of the code.

One thing the file alone can **not** show: that its last frames were cut off. For that, the last hash must be kept somewhere else
(`check_lives.py LIVES.hbp <last hash>`). This is the same finding as in the seat experiments: agreement inside one source does not replace a reference outside.

**Outside comparison** (floating point, kept out of the repository, support only): 150 random worlds of 2 to 5 particles were also computed with ordinary matrices in a
standard numerical library. 600 mean values agree to 2·10⁻¹⁵, and all 7,672 `OWN` / `SHARED` marks are the same.

## Run it

    python3 -B metatag_v3/test_v3.py                              # everything, about 10 seconds
    python3 -B metatag_v3/experiments.py                          # the eleven experiments
    python3 -B metatag_v3/check_lives.py metatag_v3/LIVES.hbp     # the outside reader

Python 3 only, no packages.

## Limits

- Small worlds: 2 to 7 particles, each with two states. The state doubles with every particle; the lives double with every fork (`lives.py` is used up to 12 forks).
- The gates are H, T, S, X, Z, CX, CZ. They can come as close as wanted to any other step, but in this version nothing is a field in space.
- This is not a gauge theory. It says nothing about the Yang–Mills mass gap.
- Written and checked by one AI (Claude). No second reader yet.
