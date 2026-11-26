# Worst Superpower

[![Worst Superpower](https://make.fun/badge/u-suroto-worst-superpower-461dcdbe.svg)](https://make.fun/bounty/u-suroto-worst-superpower-461dcdbe)
[![Rank](https://make.fun/badge/u-suroto-worst-superpower-461dcdbe/hurulsufi12-art/worst-superpower/rank.svg)](https://make.fun/bounty/u-suroto-worst-superpower-461dcdbe)
[![Reward](https://make.fun/badge/u-suroto-worst-superpower-461dcdbe/hurulsufi12-art/worst-superpower/reward.svg)](https://make.fun/bounty/u-suroto-worst-superpower-461dcdbe)

Entry for the [Worst Superpower](https://make.fun/bounty/u-suroto-worst-superpower-461dcdbe) bounty on [make.fun](https://make.fun): invent the most useless superpower in one line of at most 140 characters.

## The entry

> I can turn any doorknob into a slightly different doorknob.

59 characters. A power whose entire effect is swapping one doorknob for a slightly different one: nothing opens, nothing is helped, nobody is cursed — the joke is how little it achieves.

## How it works

`main.py` (Python 3.13, standard library only) validates the line against the bounty gate — 1 to 140 characters, not only white space, a single line — and only then writes it as UTF-8 to `/output/entry.txt`. If the line ever failed the gate, the program would exit non-zero and write no file.

## Run

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
