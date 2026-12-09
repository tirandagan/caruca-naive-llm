# SCRAPPED: measured under the inherited en_US.UTF-8 locale

Tiran's decision, 2026-12-08: every JARVIS job is pinned to the C locale (`LC_ALL=C LANG=C`), and every result measured
before the pin is scrapped and redone. This folder ran under `LANG=en_US.UTF-8`, inherited from the Mac's ssh session
through `sbatch`, which makes GNU sort, tr and grep several times slower and inflates bash times and PaSh's speedup ratio.
The records stay for history and are **not to be cited**. The redo runs with the same job script, pinned, in a sibling folder.
