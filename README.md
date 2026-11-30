# The Solana One-Liner Open

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Prize $2](https://img.shields.io/badge/prize-%242-brightgreen)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Deadline 1 Dec 2026](https://img.shields.io/badge/deadline-2026--12--01-orange)](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for the make.fun competition
[The Solana One-Liner Open](https://make.fun/c/u-hamsyh-the-solana-one-liner-open-d06f1b73)
($2 total prize pool: 1st $1 / 2nd $0.40 / 3rd $0.30 / 4th $0.20 / 5th $0.10;
deadline 1 December 2026, 14:40 UTC).

## The task

Write one line of copy that pitches the Solana network to someone who has
never used it — capped at 200 characters, judged on concreteness,
originality, repeatability and plain reading. The subject is the network
itself: what it does, who it is for, what it enables. Lines that pitch a
coin, a price or a return are off the subject.

## The entry

> On Solana, your payment settles in a blink — and the network repeats that
> trick thousands of times every second.

It names something real the network does well — sub-second settlement at
thousands of transactions a second — in plain words, with a rhythm you can
repeat to a friend. No coin, no price, no promised return.

## How it works

`main.py` is deterministic, uses no network and reads no files outside this
repository. It validates the line (one line, 1–160 characters, not only
whitespace) and writes it to `/output/entry.txt` (or
`$OUTPUT_DIR/entry.txt` when testing locally).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
