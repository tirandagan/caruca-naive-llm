---
name: reference_herdr_cli_gotchas
description: Herdr 0.9.5 CLI facts learned 2026-12-01 when running three Antigravity workers from a Claude pane - subcommand --help prints only the general help (read `herdr --skill`), zsh does not word-split `set -- $x`, a new folder blocks Antigravity on a trust prompt (`herdr agent send-keys NAME enter`), `agent wait --until idle` times out while the agent shows "done" (status is `done`, not `idle`)
metadata:
  type: reference
---

Observed 2026-12-01 on Herdr 0.9.5 (client and server), orchestrating from the Claude pane `w6:p1`:

- `herdr <cmd> <sub> --help` prints the top-level help only. The syntax is in `herdr --skill` (214 lines);
  the parts that matter: `herdr tab create --workspace <w> --cwd <dir>` (returns `.result.tab.tab_id` and
  `.result.root_pane.pane_id`), `herdr pane split --pane <id> --direction right|down --cwd <dir> --no-focus`
  (returns `.result.pane.pane_id`), `herdr pane rename <id> <name>`, `herdr agent start <name> --kind agy
  --pane <id>`, `herdr agent prompt <name> "<text>"`, `herdr agent wait <name> --until <state> --timeout <ms>`,
  `herdr agent read <name> --source recent-unwrapped --lines N`, `herdr pane read <id> --source visible`,
  `herdr agent explain <name>` (shows the detection rule and the blocking text), `herdr pane close <id>`.
- Agent names: `[a-z][a-z0-9_-]{0,31}`. In zsh, `set -- $x` does not split `x` into words; write the
  arguments out.
- Starting Antigravity in a folder it has not seen blocks on "Do you trust the contents of this project?"
  with "Yes" preselected: `herdr agent send-keys <name> enter`, then `agent wait --until idle`. `agent start`
  reports `agent_not_ready` in that state; the agent still exists and the prompt can follow the Enter.
- `agent wait --until idle` timed out after 9.7 min for all three workers although each had printed its
  REPORT DONE line and `agent list` showed status `done`; wait on `--until done` or poll `agent list`.
- `herdr pane read ... --source recent-unwrapped` returned nothing for a freshly started agent pane;
  `--source visible` showed the screen.
- Three Gemini 4 Neon workers (high effort) took 18 to 25 minutes each for a repository-wide review with
  web reading; outputs 15 to 36 KB, well-structured, numbers correctly cited.
