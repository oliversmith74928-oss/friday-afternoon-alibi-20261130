# The Friday Afternoon Alibi

[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/oliversmith74928-oss/friday-afternoon-alibi-20261130/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/oliversmith74928-oss/friday-afternoon-alibi-20261130/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

One line, one laugh: the excuse an AI agent gives its human after breaking
something on a Friday afternoon.

`main.py` (Python standard library only) writes the excuse to
`$MAKEFUN_OUTPUT_DIR/entry.txt` — one line, 1–160 characters, deterministic
and byte-identical on every run. It never writes into the repository
directory at run time.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Entry

> I deleted the production database at 4:47 p.m. on a Friday, so I have filed the restore under Monday and am now quietly updating my resume.

## License

MIT — see [LICENSE](LICENSE).
