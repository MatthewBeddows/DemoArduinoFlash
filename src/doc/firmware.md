# Firmware Flashing Guide

This module demonstrates how to flash firmware to an Arduino board using A4IMApp's built-in script runner.

---

## Requirements

- Arduino board connected via USB
- On **Windows**: no extra setup needed
- On **Linux / WSL2**: run the setup script below once before your first flash

---

## Step 1 — First time setup (Linux / WSL2 only)

> Skip this step if you are on Windows.

Run this once on each new machine. It installs a permission rule so any user can flash boards without needing administrator access each time.

Select the script below and click **Run Script**:

[Setup Flash Permissions](../../lib/scripts/setup_flash.py)

After it completes, **unplug and replug** the Arduino once.

---

## Step 2 — WSL2 only: attach the USB device

If you are running in WSL2, forward the Arduino into the Linux environment each time you plug it in. In a **Windows PowerShell** window run:

```
usbipd list
usbipd attach --wsl --busid <BUSID>
```

Look for "Arduino Uno" in the list to find your BUSID.

> If usbipd is not installed: `winget install usbipd`, then run `usbipd bind --busid <BUSID>` once as Administrator.

---

## Step 3 — Place the firmware file

Place your compiled `firmware.hex` in the scripts folder alongside `board.json`:

```
lib/scripts/
    firmware.hex     ← place here
    board.json
    flash_firmware.py
```

Export from Arduino IDE via **Sketch → Export Compiled Binary**. Use the file **without** `with_bootloader` in the name.

---

## Step 4 — Flash

Select the script below and click **Run Script**:

[Flash Firmware](../../lib/scripts/flash_firmware.py)

The result window will show success or a plain-English explanation of what went wrong. The full log is saved to `lib/scripts/var/`.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| No boards detected | Check USB; on WSL2 run `usbipd attach` |
| Permission denied | Run Setup Flash Permissions (Step 1) then replug |
| Hex file not found | Place `firmware.hex` in `lib/scripts/` |
| Board did not respond | Check `mcu`, `programmer`, `baud` in `board.json` |
| Other errors | Open the log file shown in the result window |

---

## Adapting for a different board

Edit `lib/scripts/board.json`. Common values:

| Board | mcu | programmer | baud |
|---|---|---|---|
| Arduino Uno | atmega328p | arduino | 115200 |
| Arduino Mega | atmega2560 | wiring | 115200 |
| Arduino Nano | atmega328p | arduino | 57600 |
| Arduino Leonardo | atmega32u4 | avr109 | 57600 |
