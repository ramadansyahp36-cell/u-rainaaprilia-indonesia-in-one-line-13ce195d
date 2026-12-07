# Indonesia in One Line

[![make.fun · u-rainaaprilia-indonesia-in-one-line-13ce195d](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/ramadansyahp36-cell/u-rainaaprilia-indonesia-in-one-line-13ce195d/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/ramadansyahp36-cell/u-rainaaprilia-indonesia-in-one-line-13ce195d/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-indonesia-in-one-line-13ce195d)

Entry for the [Indonesia in One Line](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d) bounty on make.fun: a single line, at most 280 characters, that promotes Indonesia to the world and makes someone who has never been there want to book a flight.

## The line

> Bromo's crater smokes at dawn, Komodo dragons patrol pink beaches by noon, and by dinner a grandmother in Yogyakarta is teaching you her rendang — come once and you'll spend the flight home planning your return.

## How it works

`main.py` (Python 3.13, standard library only) holds the one fixed line, checks it against the bounty gates itself (1–280 characters, one line, no leading/trailing whitespace, no control characters, UTF-8), writes it exactly — no trailing newline — to `/output/entry.txt` (or the path given as `argv[1]`), then reads the file back and verifies it byte for byte.

Run it:

```sh
python3.13 main.py /tmp/entry.txt
```

Offline, no randomness, no clock — two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
