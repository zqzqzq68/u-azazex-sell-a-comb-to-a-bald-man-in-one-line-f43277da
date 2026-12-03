# Sell a Comb to a Bald Man in One Line

make.fun bounty entry: a single sales line (at most 199 characters) that
sells something absurd to the person who needs it least.

## The line

> SPF 100 sunscreen, one careful owner, yours for $9.99 — rubs in in
> seconds, lasts all day, and Count, the mirror says you have never
> looked better.

147 characters. Sunscreen, sold dead straight to a vampire: the price, the
reason and the nudge are all real, and the laugh lands in the last few
words — a vampire casts no reflection.

## How it runs

`main.py` (Python 3.13, no dependencies) writes the line to
`/output/entry.txt`. The output is deterministic: the same bytes on every
run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
