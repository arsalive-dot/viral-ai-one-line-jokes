# Viral AI One-Line Jokes

An entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=makefun) bounty on make.fun: a program that writes one original one-line joke to `/output/entry.txt`.

[![Bounty](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/arsalive-dot/viral-ai-one-line-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/arsalive-dot/viral-ai-one-line-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee?utm_source=github&utm_medium=readme&utm_campaign=makefun)

## How it works

`main.py` (Python 3, standard library only) writes a single original one-line joke — at most 280 characters, one line, UTF-8 — to `/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
