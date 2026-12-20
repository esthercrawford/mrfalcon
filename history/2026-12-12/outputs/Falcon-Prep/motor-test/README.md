# Mr. Falcon · Unloaded pitch test

Prepared for the ESP32-S3 board used for the paired-eye UART build. Compiled and host-tested only. No physical motor test or upload performed. The app leaves the eyes idle. The existing eye source is unchanged.

## Before installation

Keep the motor, motor supply and driver isolated from the ESP32 during upload and initial logic tests. Verify the actual board and partition table, back up its current contents and preserve its bootloader and partition table. The saved eye binary is from the prior build directory, not a readback. Both binaries here are app images only for the previously documented Board 1 factory slot at 0x10000. Avoid generic full uploads.

## Signals

| Wire | ESP32 | TMC2209 |
|---|---|---|
| Blue | GPIO8 | EN, high disables |
| Yellow | GPIO15 | STEP |
| Green | GPIO16 | DIR |
| Gray | 3V3 | VIO |
| Purple | GND | logic GND |

Hardware must hold EN high during reset and power transitions. Firmware cannot enforce this before startup. Check the [driver specifications](https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.08.pdf) and the project electrical notes. Treat the earlier possible polarity reversal as a hardware risk. Verify driver integrity, polarity, ground, current limit, coil pairs, and independent power cutoff before a motor test. The reported 316 mV reference is unverified. Bench supply current limiting does not set winding current.

## Logic test with driver disconnected

Use UART0 at 115200 baud with newline. Verify EN high and STEP low at idle with a logic analyzer. Send STATUS to check for IDLE. Send ARM PITCH, then press and hold BOOT within five seconds, after startup. Do not hold BOOT during reset. After 80 ms held, EN goes low and up to 16 pulses follow, spaced 30 ms apart. Release the button or send STOP to cancel. EN returns high after the burst. Check the physical signals before connecting hardware. The program reports pulses commanded and has no position feedback. A physical test requires a secured unloaded motor with belt removed. Never change wiring under power.

## Rebuild and host checks

Run from this directory with PlatformIO and a C++17 compiler.

```sh
pio run -e motor_uart
clang++ -std=c++17 -Wall -Wextra -Ichecks checks/test.cpp -o /tmp/falcon-pitch-check
/tmp/falcon-pitch-check
shasum -a 256 -c SHA256SUMS
```
