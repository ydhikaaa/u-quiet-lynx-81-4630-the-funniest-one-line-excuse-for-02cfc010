# The Funniest One-Line Excuse for Being Late

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/ydhikaaa/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/ydhikaaa/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/c/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

A make.fun entry: a small deterministic Python program that writes
exactly one line — a funny excuse for being late, at most 120
characters — to `/output/entry.txt`.

## How it works

`main.py` holds the excuse as a constant, asserts it is a single line
of 1–120 characters, creates `/output` if needed, and writes the line
as UTF-8 with mode `0644`. No model call, no network, no randomness:
every run produces byte-identical output.

The excuse itself is a dry, specific little story — a toddler, a toy
oven, a pretend croissant charged as ransom for the car keys — ending
on the narrator's undignified admission that the ransom was paid.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
