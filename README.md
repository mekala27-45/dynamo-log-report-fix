# log-report: fixed Terminal-Bench 2 (Harbor) task

A repaired version of the `log-report` task. The underlying problem is simple:
parse an Apache-style access log at `/app/access.log` into a small JSON report
at `/app/report.json` with `total_requests`, `unique_ips`, and `top_path`. The
exercise was about fixing the broken authoring, not the domain.

## What was broken and how it was fixed

Format
- `task.toml` declared `artifacts` as a string pointing at `/app/out.json`, a
  file the task never writes. Fixed to a top-level array with the real path:
  `artifacts = ["/app/report.json"]`.

Environment
- The Dockerfile used `FROM python:latest` (unpinned, floating tag). Fixed to
  the approved `python:3.13-slim-bookworm` pinned by `@sha256` digest.
- The image copied `solution_hint.py`, the reference solution, straight into the
  agent's environment. Removed from the build context, with a `.dockerignore` as
  a second guard.

Verifier
- The tests only checked that `report.json` existed and was non-empty, so any
  non-empty file passed. Rewritten to load the JSON and assert the exact keys,
  the value types, and the three correct values.
- `test.sh` wrote the reward to `/app/reward.txt` (Harbor reads
  `/logs/verifier/reward.txt`) and produced no `ctrf.json`. Fixed to write the
  reward to the correct path, emit `ctrf.json`, and always leave a reward.

Instruction
- `instruction.md` never named the output file, gave no schema, used no absolute
  paths, listed no numbered criteria, and omitted the required timeout line.
  Rewritten to be unambiguous and to match the verifier one for one.

## Calibration

Built and run with Docker (the pinned base image, pytest baked in):

- oracle: reward 1 (4 of 4 tests pass)
- nop: reward 0 (no report produced)
- bugged solver (off-by-one request count): reward 0 (only the count test fails)

`scripts/calibrate.sh` repeats these three runs with plain Docker, no Harbor
needed, and CI runs it on every push.

## Layout

    log-report/
      task.toml
      instruction.md
      environment/Dockerfile
      environment/access.log
      solution/solve.sh
      solution/solve.py
      tests/test.sh
      tests/test_outputs.py

Run it with Harbor from the repo root:

    harbor run -p log-report -a oracle     # reward 1
    harbor run -p log-report --agent nop   # reward 0
