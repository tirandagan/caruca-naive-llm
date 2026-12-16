<!-- ATTRIBUTION-NOTICE:START -- required by LICENSE-TEMPLATES.md, do not remove -->
<!-- caruca-naive-llm analysis document. Created by Tiran Dagan. Copyright (c) 2026 Tiran Dagan.
     Licensed under the PolyForm Noncommercial License 1.0.0
     https://polyformproject.org/licenses/noncommercial/1.0.0
     Noncommercial use only. Commercial use is prohibited. -->
<!-- ATTRIBUTION-NOTICE:END -->

# Pull requests prepared for PaSh, for Tiran's review (task 026)

**State, 2026-12-16: all opened at Tiran's word:** binpash/pash #797 (redirect, opened first as Michael asked), #798 (test harness), #799 (attached values, pash side), #800 (speedup check), and binpash/annotations #28 (attached values, annotations side; fork `tirandagan/annotations` created for it, the clone's `origin` renamed `upstream`). Bodies are the drafts below, unwrapped, with "draft N" replaced by the PR numbers. **Earlier state, 2026-12-15: nothing pushed, no pull request open.** Each branch lives in a local worktree of the Mac clone
`~/dev/stevens/pash` (fork `tirandagan/pash` as `origin`, `binpash/pash` as `upstream`) or of the annotations clone
`~/dev/stevens/pash-annotations-repo`. Every branch starts from upstream `main` as of 2026-12-15 (`binpash/pash` `42a8b87`,
`binpash/annotations` `207899d`). Michael Greenberg asked for the fixes as pull requests, the redirect fix first.

| # | Draft | Repository | Branch, worktree | What it does |
|---|---|---|---|---|
| 1 | [01_ci_test_inputs.md](01_ci_test_inputs.md) | binpash/pash | `ci-test-inputs`, `~/dev/stevens/pash-ci` | makes the compiler tests read real input and notice a fallback to bash |
| 2 | [02_redirection_fd.md](02_redirection_fd.md) | binpash/pash | `fix-redirection-fd`, `~/dev/stevens/pash-redir` | **the redirect fix** (B7): `> file` and `< file` stop parallelization |
| 3 | [03_attached_option_values.md](03_attached_option_values.md) | binpash/pash and binpash/annotations | `fix-attached-option-values` in both | B6: `head -n1`, `cut -d,`, `head -5`, `awk -v`, `tail -n 1` stop parallelization |
| 4 | [04_ci_speedup_smoke.md](04_ci_speedup_smoke.md) | binpash/pash | `ci-speedup-smoke`, `~/dev/stevens/pash-speedup` | a speedup check on a few simple pipelines (Michael's CI question) |
| - | (open since 2026-11-20) | binpash/pash | `fix-ir-arg-import`, PR #795 | B5: missing `Arg` import |

**Order.** 1 first: without it the tests of 2 and 3 pass whether or not the fix is there (the test inputs are missing and the
exit code is ignored, see 1). 2 is the high-priority fix and can be reviewed at once; its description says its tests bite only
with 1. 4 needs 1's input fix.

**Blockers to opening them.**

1. **Tiran's word**, and whether to open them now or after Michael has seen this list (he is away until next week).
2. **Fork pull requests get no CI run.** PaSh's workflows use `pull_request_target` and check out the pull request's head, which
   the repository refuses for forks; #795's checks have failed within seconds at checkout since 2026-11-20. Each description
   therefore carries the local test results. A maintainer can run the workflows, or upstream #793 changes the rule.
3. Commits need a DCO sign-off (`git commit -s`), as #795 had; no AI credit line (Tiran's rule).

**Not a blocker:** draft 1 does not turn CI red; with it, `main` passes 100 of 100 runs on real inputs (see 01).
