# Parts used

| Part | Value / type | Where |
|---|---|---|
| Microcontroller | Arduino Uno | clock, counter and memory stand-in |
| Op-amps | 741 (3) | DAC, low-pass filter, volume stage |
| Resistors, DAC ladder | 20 kΩ (10) and 10 kΩ (7) | R-2R ladder |
| Trimpot | 10 kΩ | DAC offset |
| Filter resistors | 330 Ω (2) | Sallen-Key R1, R2 |
| Filter capacitors | 220 nF (marked 224), 100 nF (marked 104) | Sallen-Key C1, C2 |
| Volume input | 10 kΩ resistor, 220 nF capacitor | high-pass and input |
| Volume pot | B10K (linear) | feedback resistor |
| Output resistor | 330 Ω | between volume output and jack |
| Jack | Jaycar PS0133, 3.5 mm stereo PCB socket | headphones |
| Supply | two 9 V batteries (alkaline) | +9 V, 0 V, -9 V |
| Test gear | Protech QC1938 scope with built-in generator | measurements |
| Other | solderless breadboards (3), jumper wires | |

Capacitor markings: 104 means 100 nF, 224 means 220 nF, 474 means 470 nF, 105 means 1 µF. DAC feedback resistor: value not recorded yet.
