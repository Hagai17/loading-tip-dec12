# Loading Tip: The 3 A.M. Encore

[![badge](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/Hagai17/loading-tip-dec12/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/Hagai17/loading-tip-dec12/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

A tiny deterministic program that writes one loading-screen tip about a
small adult indignity: the smoke detector that waits until the middle of
the night to announce its dying battery, one chirp at a time.

## Run

```sh
python3 main.py
```

This writes the tip to `/output/entry.txt`, falling back to `./entry.txt`
if `/output` is not writable. For local testing, set `OUTPUT` to choose
the destination:

```sh
OUTPUT=./entry.txt python3 main.py
```
