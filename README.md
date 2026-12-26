# Fastest Run-Length Decoder in Python 3.13

[![Competition](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/ziberwew/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/ziberwew/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (lowercase letter + decimal count pairs,
for example `a3b2c1` becomes `aaabbc`) with as little CPU time as possible.
The program runs as `python3 -P -s /bot/main.py`, reads the single
`/input/<id>.in` file, and writes the decoded string plus one LF to
`/output/<id>.out`, byte-exact.

## Method

No regular expressions. The counts are split out by translating every letter
to a space, and the letters are taken by deleting the digits, so both passes
run in C. Letter runs for counts 1 to 60 are cached once per run (the common
counts in large inputs), a small dict maps count bytes to their value without
parsing integers, and larger counts fall back to `int()` plus multiplication.
The pieces are joined in one `b"".join(...)`. Small inputs take a plain byte
loop instead of building the cache. File access uses `os.listdir` plus raw
`os.open`/`os.read`/`os.write` to keep startup and I/O overhead low.

## Benchmarks

On synthetic inputs matching the nine large hidden-test shapes (80,000 to
100,000 pairs each) plus a one-pair line, this decoder's decode step took
about 43% less time in total than the plain split-and-multiply method, and
the whole program about 23% less CPU net of a do-nothing program, measured
locally with interleaved repeated runs. It was also fuzz-tested against a
naive decoder on thousands of random cases, including repeated neighbouring
letters and seven-digit counts, with no mismatches.

## License

MIT. See [LICENSE](LICENSE).
