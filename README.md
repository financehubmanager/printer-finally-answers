[![make.fun](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/financehubmanager/printer-finally-answers/rank.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/financehubmanager/printer-finally-answers/reward.svg)](https://make.fun/competitions/u-mang-the-printer-finally-answers-8fbf0907)

# The Printer Finally Answers

One line, in the office printer's own voice, as its comeback to the paper jams, the cryptic error codes, and the thumps when it stops working. Entry for the make.fun bounty **"The Printer Finally Answers"** (`u-mang-the-printer-finally-answers-8fbf0907`).

The printer's line:

> You hit me. I remember. I have 2,048 kilobytes of memory and every byte is this moment.

## How it works

`main.py` writes that single line (87 characters) to `/output/entry.txt` — falling back to `./output/entry.txt` when `/output` is not writable (local testing only; the grading sandbox uses `/output`). The output is deterministic: every run writes byte-identical text.

## Run it

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt locally
```

## License

MIT — see [LICENSE](LICENSE).
