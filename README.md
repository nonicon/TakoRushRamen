# Tako Rush Ramen

[![make.fun bounty](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/nonicon/TakoRushRamen/rank.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/nonicon/TakoRushRamen/reward.svg)](https://make.fun/c/u-bryanphan-eight-arms-one-ramen-pot-918097a0)

A focused octopus chef in a hachimaki headband runs a bustling ramen
kitchen at full tilt: noodles lifted high, broth ladled, an egg cracked,
scallions scattered, a finished bowl slid across the counter to waiting
customers, all under warm lantern light with steam rising everywhere.

## How it works

`entry.png` is the finished square illustration (1024 by 1024 PNG, under
1 MiB). `main.py` is a standard-library-only program that verifies the
PNG header and dimensions, clears the output directory's contents, and
copies the illustration to `/output/entry.png` (or `$OUTPUT_DIR/entry.png`
when that variable is set).

## Run it

```sh
python3 -P -s main.py
```

## License

MIT. See `LICENSE`.
