# The 5 A.M. Alarm Text

[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yeshen18260843523-arch/makefun-5am-alarm-text/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yeshen18260843523-arch/makefun-5am-alarm-text/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

Nobody's dream ends properly. You are always mid-chase, mid-wedding, or mid-sentence from someone who was about to explain everything — and then the alarm cuts to black. So this entry gives that interruption the voice it deserves: not a cheerful chime, but a network executive with a spreadsheet, informing you that the rest of the season has been cancelled. No finale, no wrap-up episode, no closure about why your childhood home had a second staircase.

The last three words do the heavy lifting. "Effective immediately" is pure corporate frost, the phrase companies use when they do not want a conversation about it, and dropping it onto a half-finished dream makes the alarm feel less like a clock and more like a decision somebody made about you in a meeting you were not invited to. The single em dash is the cut itself: everything before it is the hour, everything after it is the verdict.

## How to run

```bash
python3 main.py
```

The script prints the text and stores the same line in `/output/entry.txt` without a trailing newline, making the `/output` folder first when necessary.

## What the code checks

- One line only, inside the 140-character budget.
- Opens with "It's 5 a.m." and closes with "effective immediately." — full stop included.
- The cancelled thing is specifically the rest of the dream's season, and there is exactly one em dash doing the scene cut.
