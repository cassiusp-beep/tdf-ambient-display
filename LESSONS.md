# Lessons carried in from earlier projects

Read before designing. Add new lessons at the bottom as they happen.

## From the Turntable Dragon (Expressive Mechanics, Nov 2026)

- **Tolerances stack.** A six-cam automaton jammed the night before critique: every part was close to size, but small errors added up across cams, rods and guides. Build one simple mechanism, prove it, then repeat it.
- **Budget power first.** USB gave the motor about 3 V, too weak to move the platter; a 6 V adapter through the L298N gave about 4 V. Check the supply against the load before building around it.
- **Fit the interaction to the hardware.** A motor that could only run or stop paired well with a smile as an on and off switch. Match the data mapping to what the output can actually express.
- **Fail safe.** The Arduino stopped the motor if the laptop went quiet for 2 s. Every output should have a safe state when its input disappears.
- **Document as you go.** The pivot happened fast and the best record was renders and code, not photos. Photograph each stage as it happens.
- **Parametric CAD with one fit block** let one clearance change update every part, and a printed fit-test ladder set those values before the full run.
- **Brief compliance matters.** The build drifted from the brief (Python instead of p5.js, about 4 V instead of 5 V, printed base instead of laser-cut). Check the brief's technical requirements at every milestone, not at submission.

## From Music Sampling Shoes (TUI, Nov 2026)

- **Keep a clear parts table and per-device settings** (for example `FOOT = L` or `R`) in the README so anyone can flash the right code.

## From the Ambient Display wave box (Dec 2026)

- **A fault that comes and goes after the box moves is a connection.** Wiggle every jumper one at a time while the motor runs, including the logic power (3V and GND) to the driver, before changing software or settings. On Dec 7 a loose 3V wire on the breadboard rail made the motor stop and jitter, and the slow tier was dropped on that wrong diagnosis.
- **"The board sends the right pulses" only clears the software.** The serial log reports what the board commands, not what the motor does; after that, the fault is in the wiring or the mechanism.
- **Breadboard jumpers are not showcase wiring.** Use fresh jumpers, unused rail holes, and tape or hot glue over the ends (not super glue, which can coat the contact) so a bump can't pull them.
- **Cut a backup while you are at the laser.** Nesting the laser cross posts into the spare ply of a board already in the machine cost nothing; it meant the plate could be carried even if the printed posts failed.
- **"Photoreal" means no flat surfaces.** Check every visible face of a render at 100% against the real photo; any face that is a single flat colour (print tops, cut edges, panels) is unfinished. Then add a light photographic pass (grain, vignette). Dec 13: Cassius had to ask twice for plastic texture. See docs/MISTAKES.md.
- **Light before texture.** A photoreal render needs environment light (HDRI or skylight) and a ground that bounces light; a shadow-only floor and three area lights make materials look like flat paint, and no texture fixes that. Dec 13. See docs/MISTAKES.md.
