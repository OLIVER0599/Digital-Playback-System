// Lab 4 audio playback: Arduino Uno replaces MIT's clock + counter + memory board.
//
//   Timer1 interrupt, 8 kHz  -> the "clock"          (every 125 us)
//   index into samples[]     -> the "counter"        (wraps at the end, like MIT's)
//   samples[] in flash       -> the "memory"
//   PORTD (pins 0..7)        -> DB0..DB7, to the R-2R DAC
//
// Pin 0 = DB0 (least significant bit) ... pin 7 = DB7 (most significant bit).
// Pins 0 and 1 are also the Uno's serial pins: unplug those two wires when uploading.

#include <Arduino.h>
#include <avr/pgmspace.h>
#include "samples.h"   // const uint8_t samples[] PROGMEM, NUM_SAMPLES (made by tools/wav_to_samples.py)

// Runs 8000 times a second. Keep it short: read one byte from flash, put it on the pins.
ISR(TIMER1_COMPA_vect) {
  static uint16_t index = 0;
  PORTD = pgm_read_byte(&samples[index]);   // all 8 bits change at the same instant
  if (++index >= NUM_SAMPLES) index = 0;    // loop the clip
}

void setup() {
  DDRD  = 0xFF;   // pins 0..7 all outputs
  PORTD = 128;    // mid-scale (silence) until the first tick

  cli();
  TCCR1A = 0;
  TCCR1B = (1 << WGM12) | (1 << CS11);   // CTC mode, prescaler 8 -> 2 MHz timer clock
  OCR1A  = 249;                          // 2,000,000 / (249 + 1) = 8000 Hz
  TCNT1  = 0;
  TIMSK1 = (1 << OCIE1A);                // interrupt on compare match
  sei();
}

void loop() {
  // Nothing to do: the interrupt does all the work.
}
