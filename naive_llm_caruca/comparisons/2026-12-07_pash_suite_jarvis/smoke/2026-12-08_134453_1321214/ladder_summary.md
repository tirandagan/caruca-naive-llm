# Rung 1: the width ladder

Medians of the timed repeats. Speedup = bash median ÷ PaSh median, same placement and size.
Cores busy = node CPU busy fraction × 64 over the run's window (mean / peak); memory = peak used on the node (MB).

| inputs | size | mode | width | median s | min–max s | speedup | CPU s (user+sys) | peak RSS MB | cores busy mean / peak | node mem MB | output = bash | parts compiled → executed | width lines | repeats |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gpfs | large | bash |  | 62.03 | 62.02–62.07 |  | 62.1 | 9 | 1.0 / 1.9 | 29197 | yes | 0 → 0 |  | 3 |
| gpfs | large | pash | 1 | 63.64 | 63.63–63.66 | 0.97x | 64.8 | 301 | 1.1 / 1.7 | 29197 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 8 | 8.42 | 8.41–8.42 | 7.37x | 65.0 | 68 | 7.8 / 8.9 | 29516 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 16 | 4.57 | 4.56–4.57 | 13.57x | 65.1 | 34 | 14.5 / 16.6 | 29547 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 32 | 2.79 | 2.78–2.79 | 22.23x | 65.4 | 31 | 25.4 / 32.7 | 29498 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 64 | 2.24 | 2.23–2.24 | 27.69x | 67.5 | 62 | 29.8 / 53.0 | 29600 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | bash |  | 3.10 | 3.10–3.11 |  | 3.1 | 9 | 1.1 / 1.4 | 28895 | yes | 0 → 0 |  | 3 |
| gpfs | small | pash | 1 | 3.48 | 3.48–4.33 | 0.89x | 3.6 | 28 | 1.1 / 1.1 | 28939 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 2 | 1.95 | 1.95–1.95 | 1.59x | 3.6 | 20 | 1.9 / 2.0 | 28944 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 4 | 1.17 | 1.17–1.17 | 2.65x | 3.6 | 20 | 3.1 / 3.4 | 28964 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 8 | 0.87 | 0.87–0.87 | 3.56x | 3.7 | 21 | 4.7 / 4.8 | 28990 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 16 | 0.73 | 0.73–0.73 | 4.25x | 3.8 | 22 | 4.8 / 5.8 | 29000 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 32 | 0.79 | 0.79–0.79 | 3.92x | 4.1 | 28 | 5.2 / 6.0 | 28933 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 64 | 1.10 | 1.09–1.11 | 2.82x | 4.7 | 31 | 4.6 / 4.7 | 28983 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | bash |  | 62.06 | 62.03–62.08 |  | 62.2 | 3 | 1.0 / 1.8 | 28906 | yes | 0 → 0 |  | 3 |
| shm | large | pash | 1 | 63.65 | 63.64–63.66 | 0.98x | 64.8 | 301 | 1.1 / 1.8 | 29171 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 8 | 8.42 | 8.42–8.44 | 7.37x | 65.0 | 68 | 7.7 / 9.3 | 29583 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 16 | 4.56 | 4.56–4.57 | 13.61x | 65.1 | 34 | 14.6 / 16.6 | 29518 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 32 | 2.78 | 2.78–2.78 | 22.32x | 65.4 | 31 | 21.8 / 32.4 | 29554 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 64 | 2.23 | 2.22–2.23 | 27.83x | 67.5 | 62 | 33.3 / 58.7 | 29667 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | bash |  | 3.10 | 3.10–3.10 |  | 3.1 | 3 | 1.0 / 1.2 | 29041 | yes | 0 → 0 |  | 3 |
| shm | small | pash | 1 | 3.48 | 3.48–3.48 | 0.89x | 3.6 | 28 | 1.1 / 1.1 | 29051 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 2 | 1.95 | 1.95–1.95 | 1.59x | 3.6 | 20 | 1.9 / 2.0 | 28957 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 4 | 1.17 | 1.17–1.17 | 2.65x | 3.6 | 21 | 3.3 / 3.5 | 29016 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 8 | 0.86 | 0.86–0.87 | 3.60x | 3.7 | 21 | 4.1 / 4.3 | 28996 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 16 | 0.73 | 0.73–0.73 | 4.25x | 3.8 | 22 | 5.7 / 7.2 | 28946 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 32 | 0.78 | 0.78–0.78 | 3.97x | 4.1 | 28 | 4.4 / 4.4 | 28907 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 64 | 1.09 | 1.08–1.10 | 2.84x | 4.7 | 31 | 4.6 / 4.7 | 28948 | yes | 3 → 3 | 1/1 | 3 |

## Traps

- all green: outputs equal bash's, every compiled part executed, width lines as requested, repeats within spread
