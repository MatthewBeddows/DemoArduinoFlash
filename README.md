# Demo Arduino Flash Module

A demonstration module for [A4IMApp](https://github.com/MatthewBeddows/A4IMApp) showing how to set up firmware flashing for an Arduino board.

## What's included

- `lib/scripts/flash_firmware.py` — flashes firmware to all connected Arduino boards automatically
- `lib/scripts/setup_flash.py` — one-time permission setup for Linux/WSL2
- `lib/scripts/board.json` — board configuration (pre-set for Arduino Uno)
- `src/doc/firmware.md` — step-by-step guide shown inside A4IMApp

## How to use

Open this module in A4IMApp, click **Setup** on the node, and follow the `firmware.md` guide.

To adapt for a different board, edit `lib/scripts/board.json`.

## Adapting for your own module

Copy `lib/scripts/flash_firmware.py`, `lib/scripts/setup_flash.py`, and `lib/scripts/board.json` into your own module's `lib/scripts/` directory. Only `board.json` needs to be edited. Add a link to `flash_firmware.py` in your `src/doc/` markdown file to expose it in the Scripts panel.

`flash_firmware.py` and `setup_flash.py` are generic and can be reused across any module without modification.
