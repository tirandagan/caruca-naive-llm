# Rung 5: every script under the three annotation sets (patched PaSh, C locale, 64 cores, width 16)

Koala's small inputs. Medians of three timed repeats (NLP: one repeat). 'over cap' = the run exceeded the 30-minute per-run limit. 'gave up' = PaSh ran the script as bash. Outputs equal bash's unless marked. Source folders: `rung5/<stamp>_<job>_<slice>/`; records merged in `rung5/merged/` (`numbers_jarvis.md` is the November counting script's output on 63 of the 79 scripts: the 16 NLP scripts whose instrumented pass went over the cap under some set cannot be paired across sets there).

## oneliners

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| bi-grams | 2.0 s | gave up, 2.4 s, 0.84x | gave up, 2.4 s, 0.83x | gave up, 2.4 s, 0.84x | gave up, 2.4 s, 0.84x |
| comm | 0.1 s | compiled, no split, 0.4 s, 0.17x | compiled, no split, 0.4 s, 0.16x | compiled, no split, 0.4 s, 0.17x | compiled, no split, 0.4 s, 0.17x |
| diff | 0.4 s | split, 1.5 s, 0.29x | split, 1.6 s, 0.27x | split, 1.0 s, 0.42x, **output differs** | split, 1.5 s, 0.29x |
| nfa-regex | 20.0 s | split, 1.8 s, 11.01x | split, 1.9 s, 10.67x | split, 1.8 s, 10.88x | split, 1.8 s, 11.01x |
| opt-parallel | 0.0 s | gave up, 0.3 s, 0.01x | gave up, 0.3 s, 0.01x | gave up, 0.3 s, 0.01x | gave up, 0.3 s, 0.01x |
| set-diff | 0.5 s | split, 1.3 s, 0.34x | split, 1.4 s, 0.32x | split, 1.1 s, 0.40x | split, 1.3 s, 0.34x |
| sort | 0.2 s | split, 0.6 s, 0.33x | split, 0.8 s, 0.26x | split, 0.7 s, 0.32x | split, 0.6 s, 0.33x |
| sort-sort | 0.3 s | split, 1.1 s, 0.28x | split, 1.2 s, 0.26x | gave up, 0.6 s, 0.50x | split, 1.1 s, 0.28x |
| spell | 2.6 s | split, 1.4 s, 1.87x | split, 3.4 s, 0.77x | split, 2.5 s, 1.06x, **output differs** | split, 1.4 s, 1.88x |
| top-n | 1.6 s | split, 1.3 s, 1.20x | split, 1.7 s, 0.92x | gave up, 1.9 s, 0.84x | split, 1.3 s, 1.21x |
| uniq-ips | 0.1 s | split, 0.6 s, 0.22x | split, 0.7 s, 0.18x | split, 0.7 s, 0.18x | split, 0.6 s, 0.22x |
| wf | 1.6 s | split, 1.3 s, 1.21x | split, 1.7 s, 0.92x | gave up, 1.9 s, 0.84x | split, 1.3 s, 1.20x |

## unixfun

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| 1 | 0.1 s | split, 0.5 s, 0.18x | split, 0.6 s, 0.15x | split, 0.6 s, 0.16x | split, 0.5 s, 0.18x |
| 10 | 0.1 s | split, 1.4 s, 0.07x | split, 1.7 s, 0.06x | gave up, 0.4 s, 0.24x | split, 1.4 s, 0.07x |
| 11 | 0.1 s | split, 1.4 s, 0.08x | split, 1.7 s, 0.06x | gave up, 0.4 s, 0.26x | split, 1.4 s, 0.08x |
| 12 | 0.5 s | split, 1.1 s, 0.43x | split, 1.5 s, 0.33x | gave up, 0.8 s, 0.61x | split, 1.1 s, 0.43x |
| 13 | 0.1 s | split, 0.6 s, 0.09x | split, 0.7 s, 0.08x | split, 0.7 s, 0.08x | split, 0.6 s, 0.09x |
| 14 | 1.3 s | split, 1.4 s, 0.95x | split, 1.2 s, 1.11x | gave up, 1.6 s, 0.81x | split, 1.4 s, 0.95x |
| 15 | 0.1 s | split, 0.6 s, 0.15x | split, 0.7 s, 0.13x | split, 0.6 s, 0.13x | split, 0.6 s, 0.15x |
| 16 | 0.3 s | split, 1.0 s, 0.33x | split, 1.1 s, 0.30x | gave up, 0.6 s, 0.53x | split, 1.0 s, 0.33x |
| 17 | 0.3 s | split, 1.1 s, 0.28x | split, 1.2 s, 0.26x | gave up, 0.6 s, 0.51x | split, 1.1 s, 0.28x |
| 18 | 0.0 s | split, 0.6 s, 0.05x | split, 0.9 s, 0.03x | split, 0.6 s, 0.05x | split, 0.6 s, 0.05x |
| 19 | 0.0 s | split, 0.7 s, 0.06x | split, 0.7 s, 0.05x | split, 0.8 s, 0.05x | split, 0.7 s, 0.06x |
| 2 | 0.5 s | split, 0.8 s, 0.64x | split, 0.9 s, 0.58x | split, 1.0 s, 0.55x | split, 0.8 s, 0.64x |
| 20 | 0.0 s | split, 0.6 s, 0.01x | split, 0.6 s, 0.01x | split, 0.6 s, 0.01x | split, 0.6 s, 0.01x |
| 21 | 1.8 s | split, 1.3 s, 1.38x | split, 1.6 s, 1.13x | split, 2.3 s, 0.80x | split, 1.3 s, 1.38x |
| 23 | 0.1 s | split, 0.9 s, 0.11x | split, 1.9 s, 0.05x | split, 0.8 s, 0.12x, **output differs** | split, 0.9 s, 0.11x |
| 24 | 0.1 s | split, 0.5 s, 0.15x | split, 0.8 s, 0.09x | split, 0.6 s, 0.12x | split, 0.5 s, 0.15x |
| 25 | 0.1 s | split, 0.5 s, 0.15x | split, 0.9 s, 0.09x | split, 0.6 s, 0.12x | split, 0.5 s, 0.15x |
| 26 | 0.1 s | split, 0.9 s, 0.14x | split, 1.5 s, 0.08x | split, 0.8 s, 0.15x, **output differs** | split, 0.8 s, 0.14x |
| 28 | 0.1 s | split, 1.2 s, 0.09x | split, 1.9 s, 0.06x | split, 1.1 s, 0.10x, **output differs** | split, 1.2 s, 0.09x |
| 29 | 0.1 s | split, 0.6 s, 0.14x | split, 0.8 s, 0.10x | split, 0.8 s, 0.10x, **output differs** | split, 0.6 s, 0.14x |
| 3 | 0.0 s | split, 0.5 s, 0.01x | split, 0.6 s, 0.01x | split, 0.6 s, 0.01x | split, 0.5 s, 0.01x |
| 30 | 0.2 s | split, 0.9 s, 0.17x | split, 1.5 s, 0.11x | split, 1.2 s, 0.13x, **output differs** | split, 0.9 s, 0.17x |
| 31 | 0.2 s | split, 0.9 s, 0.17x | split, 1.5 s, 0.11x | split, 1.3 s, 0.12x, **output differs** | split, 0.9 s, 0.17x |
| 32 | 0.0 s | split, 0.6 s, 0.07x | split, 0.8 s, 0.06x | split, 0.7 s, 0.06x, **output differs** | split, 0.6 s, 0.07x |
| 33 | 0.0 s | split, 0.6 s, 0.08x | split, 0.8 s, 0.06x | split, 0.7 s, 0.07x, **output differs** | split, 0.6 s, 0.08x |
| 34 | 0.0 s | gave up, 0.3 s, 0.02x | split, 1.1 s, 0.00x | split, 0.9 s, 0.01x | gave up, 0.3 s, 0.02x |
| 35 | 0.0 s | split, 0.6 s, 0.03x | split, 0.7 s, 0.03x | split, 0.6 s, 0.03x | split, 0.6 s, 0.03x |
| 36 | 0.1 s | gave up, 0.4 s, 0.28x | split, 1.1 s, 0.10x | gave up, 0.4 s, 0.27x | gave up, 0.4 s, 0.28x |
| 4 | 0.5 s | split, 1.1 s, 0.48x | split, 1.1 s, 0.45x | gave up, 0.8 s, 0.63x | split, 1.1 s, 0.48x |
| 5 | 0.1 s | split, 0.6 s, 0.14x | split, 0.7 s, 0.12x | split, 0.6 s, 0.13x | split, 0.6 s, 0.14x |
| 6 | 0.1 s | split, 0.8 s, 0.12x | split, 1.1 s, 0.08x | split, 0.7 s, 0.12x | split, 0.8 s, 0.12x |
| 7 | 0.1 s | split, 0.6 s, 0.22x | split, 1.0 s, 0.13x | split, 0.6 s, 0.20x | split, 0.6 s, 0.22x |
| 8 | 0.1 s | split, 0.6 s, 0.09x | split, 1.0 s, 0.06x | split, 0.7 s, 0.08x | split, 0.6 s, 0.09x |
| 9 | 0.1 s | split, 0.8 s, 0.07x | split, 1.2 s, 0.05x | split, 0.8 s, 0.07x | split, 0.8 s, 0.07x |

## covid

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| 1 | 18.3 s | split, 8.4 s, 2.19x | split, 15.6 s, 1.17x | gave up, 18.6 s, 0.98x | split, 8.3 s, 2.20x |
| 2 | 18.4 s | split, 8.6 s, 2.14x | split, 15.9 s, 1.15x | gave up, 18.7 s, 0.98x | split, 8.6 s, 2.14x |
| 3 | 26.7 s | split, 9.0 s, 2.97x | split, 16.5 s, 1.62x | gave up, 27.0 s, 0.99x | split, 9.0 s, 2.96x |
| 4 | 21.5 s | split, 4.7 s, 4.61x | split, 15.4 s, 1.39x | gave up, 22.1 s, 0.97x | split, 4.6 s, 4.64x |
| 5 | 20.7 s | gave up, 21.0 s, 0.98x | split, 16.0 s, 1.29x | gave up, 21.0 s, 0.98x | gave up, 21.0 s, 0.98x |

## nlp

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| bigrams | 86.6 s | gave up, 270.2 s, 0.32x | gave up, 270.1 s, 0.32x | compiled, no split, 270.0 s, 0.32x | gave up, 270.7 s, 0.32x |
| bigrams_appear_twice | 111.2 s | gave up, 297.5 s, 0.37x | gave up, 295.8 s, 0.38x | compiled, no split, 295.4 s, 0.38x | gave up, 295.8 s, 0.38x |
| compare_exodus_genesis | 159.2 s | gave up, 344.5 s, 0.46x | gave up, 345.0 s, 0.46x | compiled, no split, 344.3 s, 0.46x | gave up, 344.3 s, 0.46x |
| count_consonant_seq | 75.8 s | split, 1560.0 s, 0.05x | split, 1571.0 s, 0.05x | split, 851.1 s, 0.09x | split, 1558.5 s, 0.05x |
| count_morphs | 20.7 s | split, 1556.5 s, 0.01x | split, 1547.1 s, 0.01x | split, 1046.8 s, 0.02x | split, 1555.1 s, 0.01x |
| count_trigrams | 96.7 s | gave up, 284.3 s, 0.34x | gave up, 281.4 s, 0.34x | compiled, no split, 281.6 s, 0.34x | gave up, 285.0 s, 0.34x |
| count_vowel_seq | 16.3 s | over cap (30 min) | split, 1547.8 s, 0.01x | over cap (30 min) | split, 1545.2 s, 0.01x |
| count_words | 57.2 s | split, 1573.5 s, 0.04x | over cap (30 min) | over cap (30 min) | over cap (30 min) |
| find_anagrams | 82.3 s | gave up, 263.9 s, 0.31x | gave up, 264.1 s, 0.31x | compiled, no split, 264.0 s, 0.31x | gave up, 264.3 s, 0.31x |
| letter_words | 67.9 s | over cap (30 min) | over cap (30 min) | split, 1408.5 s, 0.05x | over cap (30 min) |
| merge_upper | 57.0 s | over cap (30 min) | over cap (30 min) | split, 1380.4 s, 0.04x | over cap (30 min) |
| sort | 252.4 s | over cap (30 min) | over cap (30 min) | compiled, no split, 309.7 s, 0.81x | over cap (30 min) |
| sort_words_by_folding | 62.4 s | over cap (30 min) | over cap (30 min) | compiled, no split, 246.8 s, 0.25x | over cap (30 min) |
| sort_words_by_num_of_syllables | 72.8 s | gave up, 256.5 s, 0.28x | gave up, 257.0 s, 0.28x | compiled, no split, 257.0 s, 0.28x | over cap (30 min) |
| sort_words_by_rhyming | 121.9 s | gave up, 303.0 s, 0.40x | over cap (30 min) | split, 1297.8 s, 0.09x | gave up, 302.9 s, 0.40x |
| syllable_words_1 | 32.6 s | split, 1796.6 s, 0.02x | over cap (30 min) | compiled, no split, 217.3 s, 0.15x | over cap (30 min) |
| syllable_words_2 | 21.0 s | split, 1789.5 s, 0.01x | over cap (30 min) | compiled, no split, 205.9 s, 0.10x | split, 1798.9 s, 0.01x |
| trigram_rec | 35.0 s | gave up, 400.3 s, 0.09x | gave up, 400.1 s, 0.09x | compiled, no split, 400.0 s, 0.09x | gave up, 399.4 s, 0.09x |
| uppercase_by_token | 17.1 s | over cap (30 min) | split, 1709.8 s, 0.01x | split, 1189.8 s, 0.01x | split, 948.0 s, 0.02x |
| uppercase_by_type | over cap (30 min) | no timing | no timing | no timing | no timing |
| verses_2om_3om_2instances | 15.7 s | over cap (30 min) | over cap (30 min) | over cap (30 min) | split, 1174.0 s, 0.01x |
| vowel_sequencies_gr_1K | 152.2 s | over cap (30 min) | over cap (30 min) | split, 1391.3 s, 0.11x | split, 1747.1 s, 0.09x |
| words_no_vowels | 19.5 s | over cap (30 min) | over cap (30 min) | compiled, no split, 231.7 s, 0.08x | over cap (30 min) |

## weather

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| temp-analytics | 5.6 s | split, 1.6 s, 3.40x | split, 1.7 s, 3.32x | split, 6.4 s, 0.88x | split, 1.7 s, 3.39x |
| tuft-weather | 7.7 s | gave up, 8.2 s, 0.93x | gave up, 8.3 s, 0.92x | gave up, 8.3 s, 0.92x | gave up, 8.2 s, 0.93x |

## analytics

| script | bash | PaSh's own | naive LLM | Caruca | PaSh's own, 2nd copy |
|---|---|---|---|---|---|
| nginx | 2.2 s | gave up, 3.0 s, 0.72x | gave up, 3.1 s, 0.71x | gave up, 3.0 s, 0.72x | gave up, 3.0 s, 0.73x |
| pcaps | 119.8 s | gave up, 125.9 s, 0.95x | gave up, 125.7 s, 0.95x | gave up, 125.0 s, 0.96x | gave up, 125.7 s, 0.95x |
| ray-tracing | 0.0 s | split, 1.0 s, 0.01x | split, 1.0 s, 0.01x | split, 0.8 s, 0.01x | split, 1.0 s, 0.01x |

## Where the two copies of PaSh's own files disagree by more than 10%

- nlp/count_vowel_seq: 1800 s against 1545 s (one of them over the cap)
- nlp/count_words: 1574 s against 1800 s (one of them over the cap)
- nlp/sort_words_by_num_of_syllables: 257 s against 1801 s (one of them over the cap)
- nlp/uppercase_by_token: 1800 s against 948 s (one of them over the cap)
- nlp/verses_2om_3om_2instances: 1800 s against 1174 s (one of them over the cap)
