# Mr Falcon · First controller and encoder session

## Board 1 status · 14 December 2026

**Already programmed. Skip the general upload instructions for this board.** Use the left USB-C socket with components up and sockets facing you. Native USB at 115200. The two original bootloader configurations restarted repeatedly. The verified combination uses the original first 64 KiB from this board's backup, plus the bench_usb_factory application at 0x10000. Physical flash is 16 MB. The factory layout addresses 2 MB with a 1 MiB application slot. External RAM is disabled. Preserve the original bootloader and table on future updates. Use an application-only write after checking the image fits. Standard PlatformIO Upload would replace the startup files.

Board 1 test log covers LEFT, CENTER, POKE, LIGHT 35 and STOP. Outputs disabled. Cold start passed after USB power was disconnected and restored. The board reported idle before commands and responded to QUIET and RESUME. Keep this board separate from the encoder board.

Open the bench checklist · Sensor reader · Print the hand guide · [Record three trials](Trials.csv) · [Hardware measurements](../checks/Measurements.csv)

**Monday’s deliverable is a measured fit and sensor log.** Keep each ESP32 board labeled. Use the first for the lamp console in bench mode and a second for the sensor probe. The project orders include a pack of three controllers. If only one works, test sequentially with power removed before changing wiring. Keep motor drivers disconnected throughout. No automatic homing.

## Before the boxes arrive

1. In the reader, click **Try sample data**. Expect 32 valid samples, no rejected readings and a final change of +1.05°. The simulated result crosses the 12-bit wrap point. Export the CSV to see its fields. Clear the session. Choose **Rehearse a trial** and click **Capture** five times for one cycle. The practice pointer advances automatically. Try three cycles and **Save trials**. Practice exports are marked Practice. Clear the session before testing hardware.
2. Print the angle guide on Letter or A4 at actual size with browser headers off. Check the 100 mm bar with a ruler. Use the card only to check gross travel, direction and repeatability. The 0.25° simulation threshold needs a better reference.
3. Prepare the [two fit samples](../build/Print.md) in the intended slicer. Confirm the printer, nozzle, actual filament and material profile at the machine. The estimated combined printing window is 2 h 19 min to 4 h 33 min on one machine before setup and cooling. Start early and run electronics checks alongside.
4. Keep a meter, insulated test surface, secured shaft fixture, paper pointer, calipers and known data cable at hand. Keep loose magnets away from children and pets. Use a captive nonmagnetic holder. Wait if the fixture cannot hold the magnet securely.

## Choose a board profile

Before uploading, read the metal can label, board revision and pin names, and identify the USB-to-UART socket. Compare with the [Espressif reference pinout and power options](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html). The Hosyond board may differ. Confirm it is a new, empty project board. Uploading overwrites existing firmware and can change flash partitions.

| Confirmed board | Controller project in controller | Sensor project in monday/encoder |
|---|---|---|
| ESP32-S3-WROOM-1-N16R8 with matching board layout | bench_n16r8 | sensor_n16r8 |
| Matching generic N8 board without PSRAM | bench | sensor |
| Other or unreadable | Hold upload | Hold upload |

The [module datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) lists 16 MB quad flash and 8 MB octal PSRAM on N16R8. The derived environments use those settings. PlatformIO may still display the N8 base board name. Check the selected environment and 16 MB build line. The original N8 profiles remain the defaults. Select the right environment explicitly.

### First controller

Open [the controller project](../controller/platformio.ini) in PlatformIO. Select the verified bench profile and the new board's serial port. With only the bare board on USB, use the selected environment's Upload task. In the [console](../console/index.html), connect at 115200 and verify simulated lamp and eyes, level 0, no movement. Stop should clear the requested level. Follow [the tag test](../Bench.md) after verifying GPIO5 and the switch contacts. Do not wire a load. Disconnect the first board before identifying the second port.

### Second controller

For the spare Hosyond on the white breadboard, skip the standard upload instructions below. Identify the spare over native USB and verify its own factory backup first. If the factory layout matches [candidate.csv](encoder/candidate.csv) and the factory header specifies 2 MB, use sensor_factory_candidate and write only the application at 0x10000 after authorization. Preserve the bootloader and partition table.

For other verified bare boards only, open [the encoder project](encoder/platformio.ini). Choose the verified sensor environment and the second board's port. Use the selected environment's Upload task with that bare board. Start a 115200 serial monitor on the UART bridge. With no sensor, BUS messages are expected if the bus starts. Close the monitor and disconnect power before wiring. This program only selects and reads sensor registers. No motor, display or lamp commands are implemented.

## Trial sensor wiring

For the spare ESP32-S3 on the white breadboard use the sensor_breadboard pin assignments with native USB, green SDA on GPIO8 and yellow SCL on GPIO9. These replace GPIO21 and GPIO47 in the table below for this build only. Verify each connection with power disconnected. Confirm the spare controller’s flash layout before programming.

Use only one AS5600 breakout. Compare the actual board's markings with its circuit before applying power. This table is a proposed bench map by function. Do not wire by physical pin order. Use USB on the controller only. Leave the wall adapter, regulators, drivers, tag and other accessories disconnected. Confirm the breakout accepts 3.3 V, bus pull-ups go only to 3.3 V, the board has sufficient spare regulator capacity, and no short is present.

| ESP32-S3 proposed label | Sensor function |
|---|---|
| 3V3 output | Confirmed 3.3 V VCC |
| GND | GND |
| GPIO21 | SDA |
| GPIO47 | SCL |

Check the breakout's direction strap, programming pin and pull-ups against the actual carrier. Keep programming inactive. OUT is unused. The [AS5600 adapter manual](https://look.ams-osram.com/m/8a0660dd2b70f413/original/AS5600_UG000240_1-00.pdf) shows address 0x36 and the need for I²C pull-ups on its reference board. Both purchased modules would share the address. Use one at a time for this test. Reserve simultaneous readout for a separate bus or multiplexer design.

## Run the hand check

1. Secure the board and target, centered on the shaft. Verify that the magnet is diametrically magnetized. Keep the mechanism unpowered and supported. Do not use adhesive or cut a shaft to make this test work.
2. Reconnect board USB. Select Turn or Nod in the reader and choose **Read USB** in a Web Serial browser. Only one app can hold the port. Alternatively paste a capture from the serial monitor. Guided capture requires live USB. For pasted logs, use the manual trial sheet and identify the marks in your own notes.
3. Start at physical center. Hold the pointer still for at least one second and press **Capture center**. Follow the prompts to capture plus, center, minus and center. Use ±15° for Turn or ±8° for Nod. Move slowly by hand. Repeat three times per axis. A capture becomes available after 21 fresh readings spanning at least one second. This checks elapsed time only. Watch for actual settling before clicking. The first center window sets the reference for that trial. Do not reset zero between marks.
4. Click **Save trials** for the summary and **Save CSV** for the raw log. Keep the pair in a folder labeled with the sensor ID. Save before clearing. A field warning, serial error, missing sequence, repeated timestamp, board time step above 100 ms or stale USB reading interrupts a trial in progress. Recenter and repeat that trial. For a disconnect, save both files, clear the reader and start a fresh session. Disconnect board power before swapping sensors.
5. Record board dimensions, chip location and lead exit against the Onshape reference spaces. Flag conflicts before designing brackets.

### How to read the summary

The report uses the median of each window relative to its first center. Return 1 and Return 2 are the signed errors after motion in opposite directions. Max span is the widest range within any of the five windows. Check it against the movement you saw. For example, a large span can mean the pointer was still moving when you clicked. The sequence columns identify the final sample of each window. Use those and the 20 preceding samples to reconstruct each median from raw counts, accounting for wraparound. The raw log uses the prior reference until the center button is pressed.

**Reversed sign** can mean the sensor faces the other way. **Check reversal** means both excursions had the same sign or one was zero. Even **Follows marks** only confirms opposite signs in the expected order. Compare excursions to the pointer and inspect both return errors. A completed trace is a record, never a clearance to run the motors. Use **Restart trial** while a trace is in progress if you miss a mark. Interrupted attempts stay in the export.

### What the results mean

The [register map](https://www.mouser.com/pdfdocs/AMS_AS5600_Datasheet_EN.PDF) defines STATUS at 0x0B and RAW ANGLE at 0x0C–0x0D. The probe asks for readings every 50 ms. Its 20 Hz log cannot validate the simulator's 20 ms freshness limit, prove accuracy, detect all failures or supervise movement. Field flags and angle are separate reads. A stuck reading can look healthy at rest. The 500 ms stale warning is a display timeout only. Save a trace with visible reversal, a return to the same mark and no errors for each axis. If any issue remains, log it and hold integration.

Run the desktop checks from this folder with a C++17 compiler, Node and jsdom 24. The native test in encoder/test.cpp uses a simulated bus. The interface tests in test.cjs and guided.cjs use a simulated serial port. No desktop test validates live wiring, magnets or the ESP32 hardware.
