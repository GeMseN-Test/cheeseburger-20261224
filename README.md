# One-Line Cheeseburger Recipe

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![entry](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/GeMseN-Test/cheeseburger-20261224.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/GeMseN-Test/cheeseburger-20261224/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/GeMseN-Test/cheeseburger-20261224/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny program for the make.fun bounty
[One-Line Cheeseburger Recipe](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27):
one line, at most 160 characters, with a classic fast-food
cheeseburger recipe — soft plain bun, thin beef patty, American
cheese, pickles, diced onion, ketchup and mustard, nothing that
breaks the resemblance.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only. The program validates the line (1–160
printable ASCII characters, no newline, no leading or trailing
space) and writes it to `entry.txt` in the output directory,
mode 0644, with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
