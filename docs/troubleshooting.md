# Troubleshooting log

Each entry is a symptom, what it turned out to be, and how I found it. The same few causes (reading breadboard strips wrongly, probe settings, loose contacts) account for most of the time lost.

## Breadboard and wiring

**Symptom:** output looked like the input and the pot did nothing (volume stage).
**Cause:** no batteries were connected. With the chip unpowered, the signal leaks through the capacitor, R1 and the pot, so pin 6 shows a copy of the input and nothing the knob does can change it. Once the batteries were on, the knob worked.
**Lesson:** an op-amp stage that "works" with the power off is not working. Check the supply before debugging the circuit.

**Symptom:** pot fell out of the board and the knob had no effect after it was put back.
**Check that settled it:** take the pot out and test it on its own (generator on one outer leg, ground on the other, scope on the wiper). It swept smoothly from 1 V to zero, so the pot was healthy and the fault was somewhere else.

**Symptom:** several wiring read-backs disagreed with the schematic.
**Cause:** columns A to E share a strip and F to J share a separate strip. Two holes that look next to each other can be on different strips, and rows on the two sides of the centre gap are not connected. Write the chip's pin-to-hole map (for example pin 1 at F14, pin 8 at E14) before wiring.

## Measurement

**Symptom:** the generator seemed to read only about 15 mV, or zero, through the breadboard leads.
**Cause:** the signal and ground jumpers were the wrong way round. Found by measuring the source alone (it read 1 V peak to peak), then adding one jumper at a time. The reading came back once the leads were connected the right way.
**Lesson:** when a reading is wrong, take the circuit out of the loop, measure the source alone, then add one piece at a time.

**Symptom:** an output that read one tenth of the expected size.
**Cause:** the probe was switched to 10X but the scope channel was set to 1X. The probe switch and the channel's probe setting must match.

**Symptom:** the multimeter display flickered and went blank.
**Workaround:** use the scope for voltages.

## Power

**Symptom:** a spark, then a hot battery.
**Cause:** the bare metal ends of the battery-clip leads were touching.
**Lesson:** test a rail through a series resistor first (680 Ω to 1 kΩ) so a mistake cannot draw much current. A swollen battery gets retired.

**Symptom:** a battery and part of the breadboard near the DAC chip were warm.
**Cause:** not found. Nothing was warm in the later sessions, but I do not claim the fault is fixed.

## Jack

**Symptom:** a tone only came out while the tab was pressed down.
**Cause:** the PCB socket's tabs are thicker and spaced differently from breadboard holes, so contact is marginal.
**What worked:** straightening the tabs until they seated, then confirming each tab with the tone test before wiring the jack into the circuit.
**Fallback:** clip leads on the tabs, or soldered wires.
