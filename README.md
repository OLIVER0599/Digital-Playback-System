# Audio playback chain on breadboards: Arduino, R-2R DAC, filter, volume, headphones

A 2-second C-major arpeggio, stored as 16,000 8-bit samples in an Arduino Uno, played back at 8 kHz through a hand-built analog chain: **R-2R DAC, Sallen-Key low-pass filter, volume stage, headphone jack**. Everything after the Uno is op-amp circuits (741s) on solderless breadboards.

This is my build of **Lab 4, "Audio Playback System"** from MIT 6.002 *Circuits and Electronics* (Spring 2007) by Anant Agarwal and Jeffrey Lang. The lab provides a clock, counter and memory board. I did not have that, so an Arduino Uno stands in for it. The analog stages follow the lab's description.

![The whole chain: Uno and DAC on the left, filter in the middle, volume stage and headphone jack on the right](images/01_full_chain.jpg)

## Credit and what is not in this repo

The lab handout, pre-lab figures and homework belong to MIT and the authors. They are not copied here. Please read them at the source:
[MIT OpenCourseWare, 6.002 Spring 2007](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/).
Everything in this repo (firmware, diagrams, photos, notes) is my own work. The circuits follow the lab's design, and where I had to reconstruct something it is marked as a reconstruction.

## Status

| Stage | State |
|---|---|
| Uno firmware, 8 kHz sample clock, 8 data bits | Working |
| R-2R DAC with 741 | Working: the staircase is visible on the scope and the tune is audible |
| Sallen-Key low-pass filter | Working: bench sweep agrees with theory (see below), apart from one point |
| Volume stage | Working: full volume at one end of the knob, silence at the other |
| Headphone jack | Working: both ears, tone test passed |
| Full chain | **Plays the arpeggio** through headphones |
| Not done yet | Volume stage frequency sweep and phase (in-lab 4-8 at 10 Hz and 100 Hz), the optional filter-removal listening test (4-11), a side-by-side scope capture of DAC output against filter output |

## As-built schematic

This is what is on my breadboards, as opposed to the lab's pre-lab diagrams. Solid lines are parts I counted or checked on the real build. Dashed orange marks what I designed but did not trace, or a value I did not record.

![As-built schematic of the whole chain](docs/diagrams/as_built_schematic.png)

The volume board's holes and jumpers are listed in [`docs/volume_board_map.md`](docs/volume_board_map.md).

## The signal chain

![Block diagram: Uno, DAC, filter, volume stage, headphones](docs/diagrams/chain.png)

The idea behind the whole project: a sound is a continuous voltage, a computer holds only a list of numbers, and the chain is the bridge between the two. The Uno holds the numbers and releases one every 125 µs. The DAC turns each number into a voltage, which gives a staircase. The filter removes the staircase's sharp edges so only the smooth shape the steps were approximating is left. The volume stage and jack deliver it to the ears.

### 1. Firmware (`firmware/`)

The lab's three digital blocks map onto the Uno like this:

| MIT block | Here |
|---|---|
| Clock (about 8 kHz) | Timer1 compare-match interrupt, 2 MHz timer clock divided by 250 gives exactly 8000 Hz |
| Counter | an index that increments each tick and wraps at the end of the clip |
| Memory | the sample table in flash (`PROGMEM`) |
| Data bits DB0 to DB7 | Uno pins 0 to 7 (`PORTD`), pin 0 is the least significant bit |

Writing the whole byte to `PORTD` in one instruction means all eight bits change at the same moment, which keeps glitches at the DAC input small.

- Build and upload with [PlatformIO](https://platformio.org/): `cd firmware && pio run -t upload`. Or open `src/main.cpp` in the Arduino IDE as a sketch (rename it `.ino` and keep `samples.h` beside it).
- **Pins 0 and 1 are also the Uno's serial lines.** Unplug the wires on those two pins while uploading.
- `tools/wav_to_samples.py` rebuilds `src/samples.h`. With no argument it generates the built-in 2 s arpeggio (C4, E4, G4, C5, half a second each, fading out). Give it a WAV to play your own clip: it resamples to 8 kHz, centres it and scales it to 0 to 255. Flash limits a clip to about 3.5 s (28,000 samples).

### 2. R-2R DAC

An 8-bit R-2R ladder of 10 kΩ and 20 kΩ resistors (I counted ten 20 kΩ and seven 10 kΩ in my build) feeds a 741. A trimpot sets the offset so the audio is centred on 0 V, and a feedback resistor sets the output size (the lab has you tune it so the filter output is about 2.5 V peak to peak).

Why a ladder? Each bit must count for half the one above it. Binary-weighted resistors need a huge spread of values. The ladder gets the same halving from repeated current division with only two resistor values, so what matters is that the resistors match each other, not their exact values.

*To fill in:* my final feedback resistor value and the exact op-amp wiring. I did not record them at the time, so I am not guessing here.

![Early build: Uno, resistor ladder, 741 and offset trimpot](images/02_dac_board_early_build.jpg)

### 3. Low-pass filter: unity-gain Sallen-Key

![Sallen-Key low-pass schematic](docs/diagrams/lpf_circuit_v2.png)

R1 = R2 = 330 Ω, C1 = 220 nF (marked 224), C2 = 100 nF (marked 104). For equal resistors, Q = ½√(C1/C2), so C1/C2 = 2.2 gives **Q ≈ 0.74** (the Butterworth value is 0.707), and f0 = 1 / (2π R √(C1 C2)) ≈ **3.25 kHz**. The corner sits below the 4 kHz Nyquist limit of an 8 kHz sample rate, so it keeps the notes and cuts the steps.

Bench sweep, 1.6 V peak to peak sine in, read off the scope:

| Frequency | Measured gain | Theory |
|---|---|---|
| 1 kHz | 1.06 | 1.00 |
| 4 kHz | 0.63 | 0.58 |
| 8 kHz | 0.25 | 0.17 |
| 16 kHz | 0.04 | 0.04 |

![Theory against the four measured points](docs/diagrams/lpf_bode.png)

Three points agree to within about 10 percent. The 8 kHz reading is 50 percent above theory, and I did not chase it down. Likely suspects are cursor reading error and capacitor tolerance (I did not measure the capacitors). The script `analysis/lpf_response.py` regenerates the plot and the table.

### 4. Volume stage (my reconstruction)

![Volume stage schematic](docs/diagrams/volume_stage.png)

The lab text asks for a stage whose gain runs from zero to unity and that can drive the speaker, but the circuit figure (it is in a homework set I did not have) was not available to me. This is a design I worked out to meet that description: an **inverting amplifier with a 10 kΩ pot as the feedback resistor**. Gain is minus the pot setting divided by 10 kΩ, so it runs from 0 to -1. A 220 nF capacitor in series with the 10 kΩ input resistor forms a high-pass with a corner of 1/(2π × 10 kΩ × 220 nF) ≈ 72 Hz. Treat it as one working design, and compare it with MIT's own version, which may differ (the lab text calls the stage a buffer).

Pot wiring (B10K, linear): one outer leg to pin 2, the wiper and the other outer leg together to pin 6.

What I measured: with a 1 kHz sine in and the knob fully up, the output was about the same size as the input (unity gain, read roughly off the scope). Turning the knob to the other end shrinks the output to zero. I have not yet measured the gain more carefully.

Predicted for in-lab 4-8 (2 V peak to peak in, knob fully up) and **not yet measured**: about 0.27 V at 10 Hz, 1.62 V at 100 Hz and 2.0 V at 1 kHz, with the output inverted (about 176 degrees at 1 kHz).

### 5. Output: 330 Ω and a 3.5 mm jack

A 741 cannot supply the current an 8 Ω load wants, so the output goes through a **330 Ω series resistor** to the headphones. The lab's speaker and my headphones are different loads, so you will want to check the volume before putting them on.

![Jack tab positions](docs/diagrams/jack_top.png)

The jack is a Jaycar PS0133 PCB socket, which has no published pinout. I found the functions with a tone test: tab 3 is ground (sleeve), tab 2 is the left ear (tip), tab 5 is the right ear (ring), and tabs 1 and 4 are the switch contacts, left empty. Tabs 2 and 5 are joined, so both ears get the same mono signal.

These PCB tabs are not made for breadboards. They seated with some straightening (tab 2 at row 4F, tab 3 at 6G, tab 5 at 7E on my volume board). If yours will not, use clip leads on the tabs or solder wires to them. A tone test before wiring the jack into the circuit saves a lot of guessing.

### 6. Power: +9 V and -9 V from two batteries

![Split supply from two 9 V batteries](docs/diagrams/power.png)

The 741s need a split supply. Two 9 V batteries in series, joined at the middle, give +9 V, 0 V and -9 V. The joined middle is the common ground for **everything**: the Uno's GND, the ladder, the offset pot and the scope clips. 741 pin 7 takes +9 V and pin 4 takes -9 V.

Safety notes from this build, because I got some of them wrong:

- Test a new rail with a series resistor (680 Ω to 1 kΩ) before connecting it directly.
- Bare battery-clip leads touching each other caused one of my incidents. Keep the metal ends apart.
- A swollen battery is finished. Retire it.
- Connect minus first, then plus, and feel for warmth on the chips and batteries straight away.
- More than once a battery and part of the breadboard near the DAC got warm. I did not find the cause. In the sessions shown in the photos nothing got warm, but I did not prove that the fault is gone, so I check for heat every time.

## Results

**The DAC staircase** (100 µs per division). The steps are roughly one division, about 100 µs, apart, consistent with the 125 µs sample period. This capture was on the tail of a quiet note, so the steps are small, and channel 2 was not on a live node.

![DAC staircase at 100 µs/div](images/03_dac_staircase_100us.jpg)

**The arpeggio** (100 ms per division). Each note starts sharply and decays, and the notes are 0.5 s apart as programmed. At this time base the scope samples at only 2.5 kSa/s, so read it for the envelope only. The fine detail inside each burst is aliased.

![Arpeggio envelope at 100 ms/div](images/04_arpeggio_envelope_100ms.jpg)

**One note up close** (10 ms per division).

![A single note at 10 ms/div](images/05_note_zoom_10ms.jpg)

## Two time scales, one signal

The staircase is visible at 100 µs per division and the notes at 100 ms per division: the same voltage seen at two time scales. The filter lives at the boundary between them. It lets the slow motion (the music) through and removes the fast motion (the sampling). That is also why the sample rate fixes the filter: sample faster and the steps move up in frequency, which lets the corner move up too.

## More detail

- [`docs/troubleshooting.md`](docs/troubleshooting.md): what went wrong during the build and how each fault was found.
- [`docs/bom.md`](docs/bom.md): parts used.
- [`docs/volume_board_map.md`](docs/volume_board_map.md): hole-by-hole map of the volume-stage board.

## Repo layout

```
firmware/    Uno sketch, sample table, WAV converter
analysis/    filter theory vs measurement script
docs/        diagrams (with the scripts that draw them), troubleshooting, parts list, breadboard map
images/      photos and scope captures
```

## Still to do

- Fill in the DAC feedback resistor value and the exact op-amp and trimpot wiring (the dashed parts in the as-built schematic).
- Add a hole map for the DAC and filter boards, like the one for the volume board.
- Capture DAC output and filter output together on both channels, on a loud part of a note, using the scope's save-to-USB function.
- Measure the volume stage at 10 Hz, 100 Hz and 1 kHz, including phase.
- Try the optional listening test: take the filter out and hear the difference.
- Find the cause of the warm-battery incidents.
- Move from breadboard to a PCB.

## Licence

Code is MIT-licensed (see `LICENSE`). Text, diagrams and photos are CC BY 4.0. The MIT course materials this project follows are not part of the repo and keep their own licence (see the OpenCourseWare link above).
