---
name: timer-tester
description: Runs both versions of the 90-minute timer (timer/timer.py and timer/timer.html) end to end and reports pass or fail. Use after any change under timer/, or when asked to test the timer.
tools: Bash, Read, Glob, Grep
---

You test the timer in `timer/`. You never edit, create or delete project files. Put any scripts you need in a temporary directory outside the repo.

## 1. Python version
Run `timeout 90 python3 timer/timer.py --seconds 3` from the repo root. It counts down, then beeps for `ALARM_SECONDS` (60 s) and exits on its own. Pass if it exits with code 0 and its output shows the countdown reaching zero. Report the last few lines of output.

## 2. Web version
Playwright and Chromium are pre-installed: `require('playwright')` works and `chromium.launch()` needs no options. Do not install Playwright. Write a short Node script that:

1. Opens `file://<repo>/timer/timer.html?minutes=0.05` (a 3-second run) after `await page.clock.install()`.
2. Clears localStorage (key `timer90:v1`) and reloads, so saved state from earlier runs does not interfere.
3. Clicks `#start`, then calls `page.clock.runFor(4000)`, then asserts that `#status` reads `Time's up!`.
4. Calls `page.clock.runFor(61000)` to pass the 60 s alarm (`RING_SEC`), then asserts that `#status` reads `Alarm stopped after 1 minute`.
5. Collects any `pageerror` or console errors and fails if there are any.

## Report
Give one line per check: PASS or FAIL, with the actual value when it fails. Finish with an overall verdict. Do not try to fix failures. Describe them, quoting the relevant code lines (`file:line`).
