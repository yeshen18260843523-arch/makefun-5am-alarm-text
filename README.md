# The 5 A.M. Alarm Clock Text-Off

[![make.fun contest](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yeshen18260843523-arch/makefun-5am-alarm-text/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/yeshen18260843523-arch/makefun-5am-alarm-text/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

This repo is the entry for the make.fun contest "The 5 A.M. Alarm
Clock Text-Off": one short line an alarm clock texts its owner at
dawn.

## The message's logic

The alarm is not the villain; it is middle management delivering a
decision made by last night's overconfident self. So the text reads
like a cancellation notice — dreams cancelled, reason attached, full
stop, no exclamation mark. The deadpan is deliberate, and `main.py`
enforces it: the line must end with a period, state the time, name
the culprit, and never shout.

## Try it

```bash
python3 main.py
```

The message is written to `/output/entry.txt` (or `./entry.txt` if
`/output` is not writable).

## Tone notes

Bureaucratic, not chirpy. A motivational alarm would say "rise and
shine"; this one files paperwork about your dreams and clocks out.
