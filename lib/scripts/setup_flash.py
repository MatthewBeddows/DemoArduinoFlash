#!/usr/bin/env python3
"""
One-time setup: installs a udev rule so any user can flash Arduino boards
without needing dialout group membership or a logout.
"""
import sys
import os
import subprocess

UDEV_RULE = 'SUBSYSTEM=="tty", ATTRS{idVendor}=="2341", MODE="0666", SYMLINK+="arduino"\n'
UDEV_PATH = '/etc/udev/rules.d/99-arduino.rules'

SETUP_COMMANDS = (
    f"echo 'Installing Arduino udev rule...' && "
    f"echo '{UDEV_RULE.strip()}' | sudo tee {UDEV_PATH} && "
    f"sudo udevadm control --reload-rules && "
    f"sudo udevadm trigger && "
    f"echo 'Setup complete! Unplug and replug your Arduino, then run Flash Firmware.' && "
    f"echo 'Press Enter to close this window...' && read"
)


def try_open_terminal():
    candidates = [
        ['wt.exe', 'wsl', 'bash', '-c', SETUP_COMMANDS],
        ['cmd.exe', '/c', 'start', 'wsl', 'bash', '-c', SETUP_COMMANDS],
        ['gnome-terminal', '--', 'bash', '-c', SETUP_COMMANDS],
        ['xterm', '-e', f'bash -c "{SETUP_COMMANDS}"'],
        ['konsole', '-e', 'bash', '-c', SETUP_COMMANDS],
        ['xfce4-terminal', '-e', f'bash -c "{SETUP_COMMANDS}"'],
        ['lxterminal', '-e', f'bash -c "{SETUP_COMMANDS}"'],
    ]
    for cmd in candidates:
        try:
            subprocess.Popen(cmd)
            return True
        except Exception:
            continue
    return False


def main():
    if sys.platform.startswith('win'):
        print("Windows detected — no setup needed, Arduino ports are accessible directly.")
        sys.exit(0)

    if os.path.exists(UDEV_PATH):
        print(f"Already set up ({UDEV_PATH} exists). All users can flash without extra permissions.")
        sys.exit(0)

    print("Opening a terminal to install the Arduino udev rule (sudo required)...")

    if try_open_terminal():
        print("Done — enter your password in the terminal window that opened.")
        print("Once it says 'Setup complete', unplug and replug the Arduino.")
    else:
        print("Could not open a terminal. Run these commands manually:\n")
        print(f"  echo '{UDEV_RULE.strip()}' | sudo tee {UDEV_PATH}")
        print("  sudo udevadm control --reload-rules && sudo udevadm trigger\n")
        print("Then unplug and replug the Arduino.")
        sys.exit(1)


if __name__ == '__main__':
    main()
