# Volume-stage breadboard map (as built)

Second breadboard. Holes are written as row then column letter, for example `G28`. Columns A to E are one strip per row and F to J are another, separated by the centre gap. Recorded by reading the board back hole by hole, then checked against the schematic.

## Chip (741, volume stage)

Pin 1 at F14, pin 8 at E14, so:

| Pin | Hole | Connected to |
|---|---|---|
| 1 | F14 | not used (offset null) |
| 2 | F13 | inverting input, from R1 and the pot's outer leg |
| 3 | F12 | ground |
| 4 | F11 | -9 V |
| 5 | E11 | not used (offset null) |
| 6 | E12 | output |
| 7 | E13 | +9 V |
| 8 | E14 | not used |

## Parts

| Part | Holes |
|---|---|
| Capacitor, 220 nF (input) | G28 and G25 |
| R1, 10 kΩ | J25 and J20 |
| Pot B10K | outer leg A15, wiper (middle leg) A16, other outer leg A17 |
| Jack tab 2 (left ear) | 4F |
| Jack tab 3 (ground) | 6G |
| Jack tab 5 (right ear) | 7E |
| 330 Ω output resistor | one leg in pin 6's row (row 12, E side), the other in row 7 (exact holes not recorded) |

## Jumpers

| Colour | From | To | Purpose |
|---|---|---|---|
| blue | D17 | H20 | pot outer leg to R1's far end and pin 2 |
| white | I13 | I20 | pin 2 to row 20 |
| red (1) | D16 | E15 | ties the wiper to the other outer leg |
| orange | C15 | C12 | pot to pin 6 (output) |
| green | B13 | left positive rail | +9 V to pin 7 |
| red (2) | left negative rail | G11 | -9 V to pin 4 |
| yellow (1) | right positive rail | I28 | carries the filter output into the capacitor. Note: this rail holds the signal, not a battery voltage |
| yellow (2) | right negative rail | J12 | ground to pin 3 |
| (not coloured in my notes) | row 4 | row 7 | joins jack tabs 2 and 5 |
| (not coloured in my notes) | row 6 | common ground | jack sleeve to ground |

The rails on this board are labelled + and - by the board, but I used two of them for signal and ground, so do not read the printed polarity as the actual voltage.
