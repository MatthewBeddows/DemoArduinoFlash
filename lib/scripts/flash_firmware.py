#!/usr/bin/env python3
"""
Flash firmware to an Arduino board using avrdude.
See firmware.md for setup instructions.
"""
import sys
import os
import json
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def get_avrdude():
    avrdude = os.environ.get('A4IM_AVRDUDE', 'avrdude')
    conf = os.environ.get('A4IM_AVRDUDE_CONF')
    return avrdude, conf


def find_arduino_ports():
    try:
        import serial.tools.list_ports
    except ImportError:
        print("WARNING: pyserial not available. Set 'port' manually in board.json.")
        return []

    ports = list(serial.tools.list_ports.comports())
    keywords = ['arduino', 'ch340', 'ch341', 'cp210', 'ftdi', 'usb serial', '2341', 'atmega']
    arduino_ports = [
        p.device for p in ports
        if any(k in (p.description or '').lower() or k in (p.hwid or '').lower()
               for k in keywords)
    ]
    return arduino_ports or [p.device for p in ports]


def flash_board(avrdude, conf, port, config):
    mcu = config.get('mcu', 'atmega328p')
    programmer = config.get('programmer', 'arduino')
    baud = str(config.get('baud', 115200))
    hex_file = config.get('hex_file', 'firmware.hex')

    if not os.path.isabs(hex_file):
        hex_file = os.path.join(SCRIPT_DIR, hex_file)

    if not os.path.exists(hex_file):
        print(f"ERROR: {hex_file} not found.")
        print("Export the firmware from Arduino IDE (Sketch > Export Compiled Binary)")
        print("and place the .hex file (not the with_bootloader one) here.")
        return False

    cmd = [avrdude]
    if conf and os.path.exists(conf):
        cmd += [f'-C{conf}']
    cmd += ['-v', '-V', f'-p{mcu}', f'-c{programmer}', f'-P{port}', f'-b{baud}',
            '-D', f'-Uflash:w:{hex_file}:i']

    print(f"\nFlashing {port}...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    combined = (result.stdout or '') + (result.stderr or '')

    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr)

    if result.returncode == 0:
        print(f"OK: {port} done.")
        return True

    print(f"FAILED: {port} (exit code {result.returncode})")
    if 'permission denied' in combined.lower():
        print("Serial port permission denied — run Setup Flash Permissions, then replug the board.")
    elif 'no such file or directory' in combined.lower() and 'tty' in combined.lower():
        print("Port not found — check USB connection. On WSL2: usbipd attach --wsl --busid <BUSID>")
    elif 'timeout' in combined.lower() or 'not in sync' in combined.lower():
        print("Board did not respond — check mcu, programmer, and baud in board.json.")
    else:
        print("See the log file for details.")
    return False


def main():
    board_json = os.path.join(SCRIPT_DIR, 'board.json')
    if not os.path.exists(board_json):
        print(f"ERROR: board.json not found. See firmware.md for setup.")
        sys.exit(1)

    try:
        with open(board_json, 'r') as f:
            config = json.load(f)
    except Exception as e:
        print(f"ERROR: Could not read board.json: {e}")
        sys.exit(1)

    print(f"Board: {config.get('board', 'Unknown')}  MCU: {config.get('mcu', 'atmega328p')}")

    avrdude, conf = get_avrdude()
    if avrdude != 'avrdude' and not os.path.exists(avrdude):
        print(f"ERROR: avrdude not found at {avrdude}")
        sys.exit(1)

    port = config.get('port', '').strip()
    if port:
        ports = [port]
    else:
        print("Detecting boards...")
        ports = find_arduino_ports()
        if not ports:
            print("No boards found. Check USB connection.")
            print("On WSL2: usbipd list, then usbipd attach --wsl --busid <BUSID>")
            sys.exit(1)
        print(f"Found: {', '.join(ports)}")

    success = sum(flash_board(avrdude, conf, p, config) for p in ports)

    print(f"\n{success}/{len(ports)} board(s) flashed successfully.")
    if success < len(ports):
        print("Check the log file for details on failures.")
    sys.exit(0 if success == len(ports) else 1)


if __name__ == '__main__':
    main()
