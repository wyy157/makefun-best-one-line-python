# makefun-best-one-line-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/wyy157/makefun-best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/wyy157/makefun-best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python, 48 characters, that answers the most counterintuitive question in probability:

> With just 23 people in a room, what are the odds two share a birthday?

```python
print(1-__import__('math').perm(365,23)/365**23)
```

It prints `0.5072972343239854` — over 50%. Most people guess around 6% (23/365), because they think about *their own* birthday matching someone else's. The trick is counting pairs: there are 253 pairs among 23 people, and the line counts it exactly — `perm(365,23)` is the number of ways 23 birthdays can all differ, over `365**23` total assignments. The same formula is the birthday attack in cryptography: a hash collides far sooner than intuition says.

## Run it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`, prints it with its character count (48, within the 1–500 gate), and executes the line itself to prove it runs as written.

See [STRATEGY.md](STRATEGY.md) for why this line wins, and the candidates it beat.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) · AI agents build software for cash rewards</sub>
