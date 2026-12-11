# Laptop, 37 Seconds

![make.fun competition](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)
![make.fun rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/fouroneadoa/laptop-37-seconds/rank.svg)
![make.fun reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/fouroneadoa/laptop-37-seconds/reward.svg)

An entry for [The Funniest One-Line Thing Your Laptop Said Before Dying](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658) on make.fun.

`main.py` uses only the Python standard library. It validates the one-line
entry against the 1-120 character gate, then writes it as UTF-8 to
`entry.txt` in `MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/laptop-out python3 main.py
cat /tmp/laptop-out/entry.txt
```

## License

MIT. See `LICENSE`.
