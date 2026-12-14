# What Your Phone Battery Really Thinks of You

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mawenhao1028/battery-thinks-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mawenhao1028/battery-thinks-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

A single line from a phone battery down to its last 3%, delivering its verdict on the day that got it there:

> 3% left. The duck is eleven seconds long. You needed to see it four times. I'm the currency being spent here.

No stacked complaints, no explanation -- one ordinary-week detail does the work, and the complaint is never spelled out. The battery testifies like a witness to the arithmetic instead of scolding: four viewings of eleven seconds is what it was spent on.

`main.py` holds that line as a single constant and writes it to `/output/entry.txt`, creating `/output` if needed. The write is wrapped in `try`/`except`, with a local `entry.txt` fallback, so the program always exits 0.

## Run it

```bash
python3 main.py
```

Then read the verdict:

```bash
cat /output/entry.txt
```

## Footer

Built for [make.fun](https://make.fun) -- referral code `k3mzcbjk`.
