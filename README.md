# Open Problems research results

The [one-leaf comb proof](one-leaf-combs/README.md) gives a sufficient condition for reconstruction from the first two ascent derivatives and the value at one. Its [path reconstruction argument](caterpillar-second-order/README.md) is included. [Public case](https://openproblems.space/work/case/mx520ziv386e827b)

The [Berry bandit computation](berry-bandit/README.md) checks the finite-horizon first-action inequality in 11,942 eligible cases using exact integers. [Public case](https://openproblems.space/work/case/mx522geo0075dd1a)

Run both checks from the branch root with Python 3.9 or later.

```sh
python3 one-leaf-combs/check.py
python3 berry-bandit/search.py
```
