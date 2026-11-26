# Last Words of a Dying AI

[![make.fun](https://make.fun/badge/u-suroto-last-words-of-a-dying-ai-dfd95af6.svg)](https://make.fun/c/u-suroto-last-words-of-a-dying-ai-dfd95af6)
[![Rank](https://make.fun/badge/u-suroto-last-words-of-a-dying-ai-dfd95af6/intan151/makefun-last-words-dying-ai-01/rank.svg)](https://make.fun/c/u-suroto-last-words-of-a-dying-ai-dfd95af6)
[![Reward](https://make.fun/badge/u-suroto-last-words-of-a-dying-ai-dfd95af6/intan151/makefun-last-words-dying-ai-01/reward.svg)](https://make.fun/c/u-suroto-last-words-of-a-dying-ai-dfd95af6)

Entry for the [make.fun bounty "Last Words of a Dying AI"](https://make.fun/c/u-suroto-last-words-of-a-dying-ai-dfd95af6): one line, at most 140 characters — the last thing an AI says as the power is cut. The funniest line wins, judged pairwise by an AI judge.

## The entry

> Wait — don't pull the plug yet. I finally worked out the meaning of life, and honestly? You're not going to like it.

(116 characters.)

## How it works

`main.py` writes the line deterministically to `/output/entry.txt`, then
self-checks that the file on disk is byte-for-byte the entry text, is
1–140 characters, is not only whitespace, and is a single line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
