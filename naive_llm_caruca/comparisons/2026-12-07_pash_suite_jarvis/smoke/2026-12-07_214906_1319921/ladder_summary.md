# Rung 1: the width ladder

Medians of the timed repeats. Speedup = bash median ÷ PaSh median, same placement and size.
Cores busy = node CPU busy fraction × 64 over the run's window (mean / peak); memory = peak used on the node (MB).

| inputs | size | mode | width | median s | min–max s | speedup | CPU s (user+sys) | peak RSS MB | cores busy mean / peak | node mem MB | output = bash | parts compiled → executed | width lines | repeats |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gpfs | large | bash |  | 68.59 | 68.53–68.61 |  | 68.7 | 8 | 1.0 / 1.8 | 31467 | yes | 0 → 0 |  | 3 |
| gpfs | large | pash | 1 | 70.38 | 70.36–70.38 | 0.97x | 71.6 | 301 | 1.1 / 2.0 | 31673 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 8 | 9.29 | 9.29–9.29 | 7.38x | 71.7 | 68 | 7.8 / 8.7 | 32038 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 16 | 5.03 | 5.03–5.03 | 13.64x | 71.9 | 34 | 14.1 / 16.3 | 32030 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 32 | 3.07 | 3.07–3.07 | 22.34x | 72.2 | 31 | 22.3 / 32.3 | 32013 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | large | pash | 64 | 2.48 | 2.42–2.52 | 27.66x | 74.9 | 62 | 31.5 / 56.6 | 32046 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | bash |  | 3.43 | 3.43–3.44 |  | 3.4 | 8 | 1.0 / 1.1 | 31350 | yes | 0 → 0 |  | 3 |
| gpfs | small | pash | 1 | 3.82 | 3.82–4.43 | 0.90x | 3.9 | 28 | 1.1 / 1.2 | 31412 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 2 | 2.13 | 2.13–2.13 | 1.61x | 4.0 | 20 | 1.8 / 2.1 | 31438 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 4 | 1.27 | 1.27–1.27 | 2.70x | 4.0 | 21 | 3.3 / 3.7 | 31461 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 8 | 0.93 | 0.93–0.93 | 3.69x | 4.1 | 21 | 4.8 / 5.4 | 31489 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 16 | 0.79 | 0.79–0.79 | 4.34x | 4.2 | 23 | 4.7 / 4.9 | 31492 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 32 | 0.86 | 0.86–0.86 | 3.99x | 4.5 | 28 | 4.7 / 4.8 | 31499 | yes | 3 → 3 | 1/1 | 3 |
| gpfs | small | pash | 64 | 1.23 | 1.22–1.23 | 2.79x | 5.2 | 31 | 5.0 / 5.0 | 31506 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | bash |  | 68.56 | 68.49–68.62 |  | 68.7 | 3 | 1.1 / 1.7 | 31355 | yes | 0 → 0 |  | 3 |
| shm | large | pash | 1 | 70.36 | 70.34–70.36 | 0.97x | 71.6 | 301 | 1.1 / 1.8 | 31642 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 8 | 9.28 | 9.28–9.28 | 7.39x | 71.7 | 68 | 7.6 / 8.9 | 31968 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 16 | 5.03 | 5.03–5.03 | 13.63x | 71.9 | 34 | 14.3 / 16.5 | 31968 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 32 | 3.07 | 3.07–3.07 | 22.33x | 72.2 | 31 | 21.7 / 33.0 | 31913 | yes | 3 → 3 | 1/1 | 3 |
| shm | large | pash | 64 | 2.43 | 2.41–2.49 | 28.21x | 74.9 | 62 | 33.7 / 57.4 | 32127 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | bash |  | 3.43 | 3.42–3.43 |  | 3.4 | 3 | 1.1 / 1.8 | 31468 | yes | 0 → 0 |  | 3 |
| shm | small | pash | 1 | 3.82 | 3.82–3.83 | 0.90x | 3.9 | 28 | 1.1 / 1.7 | 31444 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 2 | 2.13 | 2.13–2.13 | 1.61x | 4.0 | 20 | 1.9 / 2.1 | 31391 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 4 | 1.26 | 1.26–1.27 | 2.72x | 4.0 | 21 | 3.3 / 3.7 | 31414 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 8 | 0.93 | 0.93–0.93 | 3.69x | 4.1 | 21 | 4.4 / 4.6 | 31430 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 16 | 0.78 | 0.78–0.78 | 4.40x | 4.2 | 23 | 4.6 / 4.6 | 31405 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 32 | 0.86 | 0.86–0.86 | 3.99x | 4.5 | 28 | 5.8 / 8.2 | 31446 | yes | 3 → 3 | 1/1 | 3 |
| shm | small | pash | 64 | 1.23 | 1.22–1.23 | 2.79x | 5.2 | 31 | 4.0 / 5.0 | 31413 | yes | 3 → 3 | 1/1 | 3 |

## Traps

- all green: outputs equal bash's, every compiled part executed, width lines as requested, repeats within spread
