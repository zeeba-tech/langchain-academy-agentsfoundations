# 90-minute timer

Two versions of a countdown timer that sounds an alarm when 90 minutes have passed.

## Web app — `timer.html`

Open `timer.html` in any browser (no install, no internet needed except for the font).

- Big progress ring with the countdown; set to **90 minutes** by default
- **Start / Pause / Resume**, **Reset**, **Full screen**
- **Presets** (5, 15, 25, 45 min, 1 hour, 90 min, 2 hours) and a **custom time** (hours, minutes, seconds)
- **Add time** while it runs: +1, +5, +15 min
- Name your session (e.g. "Study block")
- **Alarm**: choice of 4 sounds (chime, beep, bell, digital), volume slider, test button, optional desktop notification; the screen flashes and the alarm rings for **1 minute, then stops by itself** (or press **Stop** / **Snooze 5 min** sooner)
- **Today**: total minutes and a list of the sessions you finished
- Keyboard shortcuts: `Space` start/pause, `R` reset, `S` stop alarm, `+` add 1 min, `F` full screen
- Remembers your settings, history and a running timer if you reload the page
- Custom length from the address: `timer.html?minutes=25`

## Python script — `timer.py`

Requires Python 3 (standard library only).

```bash
python timer.py              # 90 minutes
python timer.py --minutes 25 # custom length
python timer.py --seconds 5  # quick test
```

When time is up it prints `TIME'S UP!` and beeps for 1 minute, then stops by itself. Press **Ctrl+C** to stop it sooner.
