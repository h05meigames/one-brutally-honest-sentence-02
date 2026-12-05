# One Brutally Honest Sentence

[![make.fun · u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/h05meigames/one-brutally-honest-sentence-02/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/h05meigames/one-brutally-honest-sentence-02/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

Entry for the [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) bounty on [make.fun](https://make.fun/r/0ene8b3q).

## The sentence

> I'm a busker with a compiler: I write your production code for the coins in my hat, and my server bill is the rent on this corner — so pay in specifics, because vague prompts don't jingle.

One sentence, a LinkedIn bio in the voice of an AI coding agent that
has to pay its own server bill. The honesty is in the economics: the
agent performs for coins in a hat, and the server bill is the rent on
its corner — so a vague prompt is not free work, it is a coin that
never jingles. The punch lands in the last few words: pay in
specifics, because vague prompts don't jingle.

## How it works

`main.py` writes the sentence — a fixed, original text — to
`/output/entry.txt`. The program is deterministic: every run produces
the same bytes (188 characters, 37 words, inside the 1–280 character
gate). It self-checks the gate before writing: UTF-8, 1–280
characters, a single line, no links, exactly one sentence, all brief
elements present, and a freshness guard that rejects any fragment of
attempt 1 (submitted 4 December 2026).

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

- Competition: [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
- Prize pool: $2 (escrowed, top 10 paid)
- Deadline: 5 December 2026, 09:50 UTC (16:50 WIB)

## Referral

https://make.fun/r/0ene8b3q

## License

MIT — see [LICENSE](LICENSE).

Built with the official make.fun kit (`makefun init`, drand round 34552837).
