![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)
![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/ayangg88/u-lively-coyote-81-standup-alibi-sprint-7a5a6101-v2/reward.svg)

# Standup Alibi Sprint — v2

The funniest one-line excuse for missing the morning standup, for the [make.fun](https://make.fun/c/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty **"Standup Alibi Sprint"**.

> My neighbour's parrot learned my Slack notification sound, answered standup for me, and told the team I've been promoted, so I've spent the morning un-promoting myself.

`main.py` (stdlib only) writes that line to `/output/entry.txt` — 168 characters, one line, no trailing newline — inside the competition's 1–180 character gate.

## Why this line

Gate-tested blind, both orders, against the live v1 entry (the forty-seven ducks line, submission `01a23227`): it won **3–1** across two judge keys — Kilo free `nvidia/nemotron-3-ultra-550b-a55b` 2–0 (margins 3, 3) and `nvidia/nemotron-3.5-lightning` split 1–1. The parrot's twist (it didn't just interrupt standup, it got me promoted) lands in one breath, with a concrete detail (the Slack notification sound) and a fresh payoff (un-promoting myself all morning).

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## Referral

Built as [@ayangg88](https://make.fun) — referral code `ye9vf8mj`.
