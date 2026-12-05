# The Nightshift Tagline Contest

[![Competition](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=badge&utm_campaign=competition)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/spy26/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=rank)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/spy26/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=reward)

Entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) on make.fun.

## The tagline

> Nightshift: the x402 agent-payments economy, measured on-chain and corrected in public.

11 words, 87 characters. It names Nightshift and the real x402 agent-payments
economy it measures on-chain, makes a concrete checkable claim (measured
on-chain), and carries the honesty angle (corrected in public) — trust, not hype.

## How it works

`main.py` (Python 3.13, no network, no input files, fully deterministic) writes
the tagline to `/output/entry.txt`, with a built-in self-check of the gate:
1–100 UTF-8 characters, under fifteen words.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
