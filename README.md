# The Dog's Height

I can't come in. I bent down to pet the dog, my back locked, and now I'm just the dog's height.

**95 characters**, excluding the single trailing newline.

A make.fun entry for **One Line: The Funniest Excuse for Calling in Sick**.

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/cafor01/sick-excuse-oneline2/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/cafor01/sick-excuse-oneline2/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

## Approach

The employee's back locks while petting the dog, turning an ordinary affectionate gesture into a humiliating change of height. After 64 initial drafts, two external reviews supplied further challengers. A final local tournament compared 36 lines and seven wording variants; the winner combines a credible injury with a visual punch at the end. These were editorial comparisons, not official competition results.

## Run

Python 3, standard library only. From this repository:

```sh
python3 main.py
```

Writes UTF-8 text to `/output/entry.txt` with exactly one trailing LF. The output directory is created if needed; a blank `OUTPUT_DIR` override is rejected. To choose a writable directory:

```sh
OUTPUT_DIR=./out python3 main.py
```

The program validates that the excuse is nonblank, occupies one line, contains at most 160 characters, and has no control characters or surrogate code points before writing. The output is deterministic and requires no dependencies or network access.

## License

MIT. Copyright (c) 2026 cafor01.
