# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What is here

Despite the repo name, the only code so far is `timer/`, a 90-minute countdown timer with an alarm, in two independent versions. There is no build step, package manager, linter or test suite.

The same `timer/` folder is also kept in the `zeeba-tech/claude-code-projects` repo, where it is the main copy. When you change one, mirror the change into the other so they stay identical (`cmp` them).

## Running and checking

```bash
python3 timer/timer.py --seconds 3        # Python version, quick run (also --minutes N; default 90 min)
```

The web version is `timer/timer.html`, opened directly in a browser. `?minutes=N` sets the length, so `timer.html?minutes=0.05` gives a 3-second run for testing. To check it headlessly, drive it with Playwright (pre-installed in cloud sessions): click `#start`, wait, then assert `#status` reads `Time's up!`. Use `page.clock.install()` / `clock.runFor()` to fast-forward through the 1-minute alarm.

## timer.html architecture

One self-contained file with inline CSS and JS. Its only external resource is the Figtree Google Font, and it should stay dependency-free.

- **Single state object `S`** (`total`, `remaining`, `endAt`, `label`, `sound`, `vol`, `notify`, `history`), persisted with `save()` to localStorage under `timer90:v1`. `running()` means `S.endAt` is set. Time left is always computed from `endAt - Date.now()` rather than by counting ticks. Keep the key and its fields backward compatible, so saved data and a running timer survive reloads.
- **Control functions:** `start`, `pause`, `reset`, `setTotal`, `addTime`, `finish`, `stopAlarm`, `snooze`. They mutate `S`, then call `save()` and `render()`. `render()` derives every label, the ring offset and the tab title from `S`, plus `ringId` (the alarm is ringing) and `autoNote`.
- **The alarm is pre-scheduled on the Web Audio clock.** `scheduleAlarm()` creates every alarm burst for the full `RING_SEC` (60 s) ahead of time, at `ctx.currentTime + timeLeft`, because browsers throttle JS timers in background tabs. Any code that changes the end time or stops the timer must call `cancelAlarm()`, or `scheduleAlarm()` again when it is still running. `finish()` uses the pre-scheduled sound if the audio clock has reached it (`pre`). Otherwise it falls back to live `play()` driven by `setInterval`. The alarm stops itself after `RING_SEC` through `stopAlarm(true)`.
- **Audio** is synthesized with oscillators in `play()`/`tone()` (no sound files). The AudioContext needs a user gesture, so the first `pointerdown` unlocks it and re-schedules the alarm.
- **Keyboard shortcuts** are handled in one `keydown` listener. `S` only acts while the alarm is ringing, so it never cancels a scheduled alarm.
- **`window.claude.hot`** (snapshot/ready) is optional: it keeps state across a hot reload when the page is shown as a claude.ai artifact. It falls back to localStorage elsewhere.

## timer.py

Python 3 standard library only. `countdown()` uses `time.monotonic()` and sleeps until the displayed second changes. `alarm()` calls `beep()` for `ALARM_SECONDS`, then returns. `beep()` uses `winsound` on Windows; elsewhere it uses the terminal bell plus `afplay`/`paplay`/`aplay` if one is available. Ctrl+C is caught in `main()`.

## Keep in sync

When behaviour changes (alarm length, shortcuts, presets), update `timer/README.md` and the "Alarm" note in `timer.html` to match.
