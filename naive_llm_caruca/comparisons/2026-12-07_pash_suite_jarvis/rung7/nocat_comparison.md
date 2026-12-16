# Rung 7: the full-size comparison with the `cat` files withheld (task 026)

Sources: rung7/merged. Scripts: the 53 the 13 December report counted; 53 have rung 7 rows so far. Each set's ratios are taken within its own run.

| Set | Scripts | Time vs PaSh's own (geometric mean) | Slower than PaSh's own (>1.10x) | Faster than PaSh's own | Speed vs bash (geometric mean) | Faster than bash (>1.05x) |
|---|---|---|---|---|---|---|
| PaSh's own files | 53 | 1.00 | 0 | 0 | 1.51x | 33 |
| Naive LLM (rung 6, with cat) | 53 | 1.96 | 44 | 2 | 0.75x | 20 |
| Naive LLM, cat withheld | 53 | 1.26 | 20 | 4 | 1.20x | 29 |
| Caruca (rung 6, with cat) | 53 | 2.19 | 39 | 3 | 0.68x | 8 |
| Caruca, cat withheld | 53 | 1.57 | 24 | 6 | 0.96x | 21 |

Naive LLM, cat withheld: slower than PaSh's own on 20; split PaSh's own files make and this set does not: (none: same splits) 19; col 1.

Naive LLM, cat withheld: output differs from bash on 0 script(s).

Caruca, cat withheld: slower than PaSh's own on 24; split PaSh's own files make and this set does not: (none: same splits) 3; cut 11; grep 5; sed 5; sort 21; tr 7.

Caruca, cat withheld: output differs from bash on 9 script(s): oneliners/spell, unixfun/23, unixfun/26, unixfun/28, unixfun/29, unixfun/30, unixfun/31, unixfun/32, unixfun/33.

## Checks

- Timed rows missing (script and set): 0; fewer than 3 repeats: 0; over the one-hour cap: 0; scripts without an instrumented pass: 0.
- `cat` split under a no-cat set: 0.
- The runner's split label lists `cat` on 20 more script-and-set pairs where PaSh only uses `cat` to join consecutive chunks (no `cat` copies in the plan, no answer allowing a split).
- Same node class, two runs: PaSh's own time, rung 7 ÷ rung 6, geometric mean 0.991 (0.57 to 1.08, 53 scripts); bash 1.012 (0.80 to 1.44).

## Per script (seconds, median of the repeats)

| Script | bash | PaSh's own | Naive, no cat | Naive ÷ own (no cat) | Naive ÷ own (rung 6, with cat) | Caruca, no cat | Caruca ÷ own (no cat) | Caruca ÷ own (rung 6) |
|---|---|---|---|---|---|---|---|---|
| analytics/nginx | 48.5 | 49.4 | 49.4 | 1.00 | 1.00 | 49.4 | 1.00 | 0.99 |
| analytics/ray-tracing | 35.4 | 35.0 | 35.4 | 1.01 | 1.17 | 37.1 | 1.06 | 1.02 |
| covid/1 | 27.8 | 12.2 | 11.9 | 0.98 | 1.88 | 28.1 | 2.32 | 2.33 |
| covid/2 | 27.9 | 12.4 | 12.1 | 0.98 | 1.85 | 28.1 | 2.27 | 2.28 |
| covid/3 | 40.6 | 13.0 | 12.9 | 0.99 | 1.85 | 40.9 | 3.14 | 3.16 |
| covid/4 | 32.9 | 6.7 | 11.4 | 1.69 | 3.37 | 33.1 | 4.92 | 4.96 |
| covid/5 | 32.0 | 32.4 | 24.7 | 0.76 | 0.76 | 32.3 | 1.00 | 1.00 |
| oneliners/bi-grams | 236.9 | 237.6 | 239.1 | 1.01 | 0.99 | 238.0 | 1.00 | 0.99 |
| oneliners/comm | 5.9 | 6.2 | 6.2 | 1.01 | 1.01 | 6.2 | 1.00 | 1.01 |
| oneliners/nfa-regex | 1999.4 | 127.7 | 127.8 | 1.00 | 1.00 | 127.8 | 1.00 | 1.00 |
| oneliners/set-diff | 51.3 | 8.3 | 8.4 | 1.01 | 1.77 | 35.0 | 4.21 | 4.24 |
| oneliners/sort | 27.2 | 9.3 | 9.4 | 1.01 | 1.71 | 27.3 | 2.93 | 3.06 |
| oneliners/sort-sort | 42.1 | 16.7 | 16.8 | 1.01 | 1.35 | 42.4 | 2.54 | 2.50 |
| oneliners/spell | 293.6 | 32.5 | 240.8 | 7.42 | 7.40 | 167.2 | 5.15 | 5.14 |
| oneliners/top-n | 189.0 | 25.5 | 28.4 | 1.11 | 1.40 | 189.6 | 7.43 | 7.36 |
| oneliners/uniq-ips | 20.1 | 4.4 | 4.4 | 1.00 | 1.34 | 20.4 | 4.61 | 4.63 |
| oneliners/wf | 189.1 | 25.8 | 28.4 | 1.10 | 1.38 | 189.7 | 7.36 | 7.30 |
| unixfun/1 | 9.1 | 3.6 | 3.7 | 1.01 | 2.74 | 3.7 | 1.02 | 2.74 |
| unixfun/10 | 11.1 | 6.4 | 8.1 | 1.26 | 1.40 | 11.5 | 1.80 | 1.02 |
| unixfun/11 | 13.2 | 12.0 | 8.5 | 0.70 | 1.39 | 13.6 | 1.13 | 1.16 |
| unixfun/12 | 55.1 | 12.4 | 14.0 | 1.13 | 1.74 | 55.5 | 4.48 | 4.49 |
| unixfun/13 | 5.6 | 4.0 | 4.0 | 1.01 | 2.63 | 4.0 | 1.00 | 2.62 |
| unixfun/14 | 143.6 | 62.9 | 20.4 | 0.32 | 0.41 | 144.1 | 2.29 | 2.29 |
| unixfun/15 | 8.4 | 3.8 | 3.8 | 1.01 | 2.72 | 3.8 | 1.01 | 2.71 |
| unixfun/16 | 38.6 | 7.6 | 7.6 | 1.01 | 1.83 | 39.0 | 5.14 | 5.05 |
| unixfun/17 | 37.4 | 7.6 | 7.6 | 1.01 | 1.85 | 37.5 | 4.95 | 4.92 |
| unixfun/18 | 3.1 | 3.7 | 5.4 | 1.47 | 3.47 | 3.7 | 1.01 | 2.76 |
| unixfun/19 | 3.5 | 3.6 | 3.7 | 1.01 | 2.68 | 3.7 | 1.01 | 2.64 |
| unixfun/2 | 59.7 | 12.2 | 12.2 | 1.01 | 1.53 | 54.6 | 4.49 | 4.46 |
| unixfun/20 | 0.0 | 0.6 | 0.6 | 1.04 | 1.04 | 0.6 | 0.98 | 0.98 |
| unixfun/21 | 214.3 | 64.7 | 66.0 | 1.02 | 1.14 | 215.1 | 3.32 | 3.31 |
| unixfun/23 | 9.7 | 4.6 | 29.5 | 6.46 | 7.80 | 7.4 | 1.62 | 2.35 |
| unixfun/24 | 7.3 | 3.5 | 9.8 | 2.80 | 4.61 | 3.6 | 1.03 | 2.86 |
| unixfun/25 | 7.4 | 3.5 | 11.3 | 3.20 | 4.97 | 3.6 | 1.02 | 2.84 |
| unixfun/26 | 11.9 | 12.8 | 24.8 | 1.93 | 2.53 | 4.4 | 0.34 | 0.85 |
| unixfun/28 | 10.3 | 11.5 | 33.4 | 2.89 | 3.52 | 16.1 | 1.39 | 0.99 |
| unixfun/29 | 8.1 | 9.8 | 15.9 | 1.63 | 1.78 | 5.3 | 0.55 | 1.12 |
| unixfun/3 | 0.0 | 0.5 | 0.5 | 1.07 | 1.34 | 0.5 | 1.00 | 1.26 |
| unixfun/30 | 15.1 | 16.1 | 31.7 | 1.97 | 2.43 | 6.2 | 0.39 | 0.71 |
| unixfun/31 | 15.2 | 16.0 | 31.7 | 1.98 | 2.43 | 6.4 | 0.40 | 0.72 |
| unixfun/32 | 4.4 | 6.5 | 6.5 | 1.00 | 1.69 | 4.0 | 0.61 | 1.66 |
| unixfun/33 | 4.1 | 6.7 | 6.4 | 0.96 | 1.69 | 4.0 | 0.59 | 1.66 |
| unixfun/34 | 0.0 | 0.3 | 1.1 | 3.69 | 3.72 | 0.9 | 2.79 | 2.83 |
| unixfun/35 | 1.9 | 3.5 | 3.6 | 1.02 | 2.80 | 3.6 | 1.01 | 2.80 |
| unixfun/36 | 11.4 | 11.7 | 4.9 | 0.42 | 0.96 | 11.7 | 1.00 | 1.00 |
| unixfun/4 | 58.0 | 11.4 | 11.5 | 1.00 | 1.57 | 58.4 | 5.12 | 5.11 |
| unixfun/5 | 7.8 | 3.6 | 3.6 | 1.01 | 2.79 | 3.6 | 1.00 | 2.78 |
| unixfun/6 | 8.5 | 4.1 | 13.4 | 3.29 | 4.95 | 3.9 | 0.96 | 2.61 |
| unixfun/7 | 12.0 | 4.1 | 5.8 | 1.41 | 3.26 | 4.1 | 0.99 | 2.60 |
| unixfun/8 | 5.3 | 4.1 | 5.7 | 1.40 | 3.06 | 4.0 | 0.99 | 2.48 |
| unixfun/9 | 5.4 | 4.3 | 6.0 | 1.40 | 3.19 | 4.4 | 1.02 | 2.52 |
| weather/temp-analytics | 1314.8 | 472.5 | 474.4 | 1.00 | 3.06 | 1104.5 | 2.34 | 3.01 |
| weather/tuft-weather | 15.7 | 16.5 | 16.6 | 1.00 | 1.00 | 16.5 | 1.00 | 1.00 |
