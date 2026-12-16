# 90-minute timer

Two versions of a countdown timer that sounds an alarm when 90 minutes have passed.

## Web page — `timer.html`

Open `timer.html` in any browser and click **Start**.

- **Pause / Resume / Reset** buttons
- Alarm: repeating beep, the screen flashes red, the tab title changes, and a desktop notification appears (if you allow notifications)
- Click **Stop alarm** to silence it
- Custom length: `timer.html?minutes=25`

## Python script — `timer.py`

Requires Python 3 (standard library only).

```bash
python timer.py              # 90 minutes
python timer.py --minutes 25 # custom length
python timer.py --seconds 5  # quick test
```

When time is up it prints `TIME'S UP!` and beeps repeatedly. Press **Ctrl+C** to stop.
