# Paired-execution generator: specification (file-system family)

Code: `src/traceverity/generate.py`. Tests: `tests/test_generate.py`. Written 14 Dec 2026 (sprint run, Claude).

## Object
A paired program = `setup` + `steps`.
- `setup`: files `f0..f{n-1}` with content `init-<name>`, mode 0600, created identically in both runs **before auditing starts**. The name `new` does not exist at start.
- `steps`: a list of `(action_a, action_b)`. Run A performs every `action_a` in order, run B every `action_b`. This list is what the ddmin minimiser (task 2) shrinks.

## Actions
| kind | path | arg | real syscalls (executor) |
|---|---|---|---|
| open | name | create flag | `open(O_RDONLY[|O_CREAT], 0600)`, `close` |
| write | name | payload | `open(O_WRONLY|O_TRUNC)`, `write`, `close` |
| rename | name | destination name | `rename` |
| unlink | name | – | `unlink` |
| chmod | name | mode ∈ {0600, 0640, 0644, 0664} | `chmod` |

All names stay inside one sandbox directory (no absolute paths, no `..`). All modes keep owner read/write, so results do not depend on the uid; the created mode 0600 assumes the umask does not clear owner bits.

## Pair rules (checked by property tests over hundreds of seeds)
1. **Both runs act:** in every step both runs issue an action of the same kind. Runs never differ by one of them doing nothing.
2. **Minimal difference per step:** a differing step differs in exactly one field (path or argument); 1 to `max_diff` steps differ.
3. **Outcomes differ:** the generator keeps a pair only if its model predicts different final sandbox states (name, content, mode). Otherwise it draws again (bounded by `max_tries`).
4. **Deterministic:** the same seed and parameters give the same pair.
5. **Model = reality on Linux:** for generated programs, the model's final state and per-step errnos equal those of the real executor in a temporary directory (tested on this machine, not under audit).

## What this is not
The model is the generator's *expectation* for choosing pairs. Verdicts must use the independent outcome oracle (task 4), measured outside the audited process tree. A run where the oracle disagrees with the model is reported, not dropped.

## Out of scope for now
Other action families (process, network, permissions across uids), concurrency and races (needed for the Phantom-style validity experiment, task 11), and links or directories. Add them as separate families with the same rules.
