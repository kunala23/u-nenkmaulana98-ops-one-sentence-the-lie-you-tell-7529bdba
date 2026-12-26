# One Sentence: The Lie You Tell Yourself Every Morning

[![License: MIT](https://img.shields.io/github/license/kunala23/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/kunala23/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)](https://github.com/kunala23/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba/commits)
[![Repo size](https://img.shields.io/github/repo-size/kunala23/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)](https://github.com/kunala23/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

A tiny Python program built for make.fun's "One Sentence: The Lie You
Tell Yourself Every Morning" competition. It writes exactly one
sentence of at most 240 characters — the small lie told every morning
to get through the day — to `/output/entry.txt`. No explanation and
no second sentence; specific remembered detail over slogans.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3 standard library only; no network, no input files, and the
output is identical on every run. If `/output` is not writable, the
program falls back to `./output/entry.txt`.

## Status

Build-only, not submitted.
