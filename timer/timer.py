#!/usr/bin/env python3
"""90-minute countdown timer that sounds an alarm when time is up.

Usage:
    python timer.py                # 90 minutes (default)
    python timer.py --minutes 25   # custom length
    python timer.py --seconds 5    # quick test

When time is up it beeps for 1 minute, then stops by itself.
Press Ctrl+C to quit early (or to silence the alarm sooner).
"""

import argparse
import math
import os
import shutil
import subprocess
import sys
import time

ALARM_SECONDS = 60


def format_time(seconds: int) -> str:
    h, rem = divmod(max(0, seconds), 3600)
    m, s = divmod(rem, 60)
    return f"{h:d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def beep() -> None:
    """Make a sound using whatever the platform offers."""
    if sys.platform.startswith("win"):
        import winsound

        winsound.Beep(1000, 400)
        return

    # Terminal bell works in most terminals.
    sys.stdout.write("\a")
    sys.stdout.flush()

    # Best-effort louder sound on macOS / Linux desktops.
    candidates = [
        ("afplay", "/System/Library/Sounds/Glass.aiff"),
        ("paplay", "/usr/share/sounds/freedesktop/stereo/alarm-clock-elapsed.oga"),
        ("aplay", "/usr/share/sounds/alsa/Front_Center.wav"),
    ]
    for player, sound in candidates:
        if shutil.which(player) and os.path.exists(sound):
            subprocess.run([player, sound], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return


def countdown(total_seconds: int) -> None:
    end = time.monotonic() + total_seconds
    while True:
        left = end - time.monotonic()
        shown = max(0, math.ceil(left))
        sys.stdout.write(f"\r⏳ Time left: {format_time(shown)}   ")
        sys.stdout.flush()
        if left <= 0:
            break
        # Sleep until the displayed second changes.
        time.sleep(max(0.01, left - (shown - 1)))
    print()


def alarm() -> None:
    print("⏰ TIME'S UP! (rings for 1 minute; press Ctrl+C to stop it sooner)")
    end = time.monotonic() + ALARM_SECONDS
    while time.monotonic() < end:
        beep()
        time.sleep(0.6)
    print("Alarm stopped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Countdown timer with alarm (default 90 minutes).")
    parser.add_argument("--minutes", type=float, default=None, help="timer length in minutes (default 90)")
    parser.add_argument("--seconds", type=int, default=None, help="timer length in seconds (for testing)")
    args = parser.parse_args()

    if args.seconds is not None:
        total = args.seconds
    elif args.minutes is not None:
        total = int(args.minutes * 60)
    else:
        total = 90 * 60

    print(f"Timer started for {format_time(total)}. Press Ctrl+C to cancel.")
    try:
        countdown(total)
        alarm()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
