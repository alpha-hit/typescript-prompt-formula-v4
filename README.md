# One-Shot TypeScript Prompt Formula v4

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/alpha-hit/typescript-prompt-formula-v4/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/alpha-hit/typescript-prompt-formula-v4/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A paste-ready one-shot prompt that ships a TypeScript feature in a single
pass. Final-round polish of the v3 entry (round 2: rank 582 of 3,021,
score 488,834).

## What changed vs v3

- **Four slots, not two:** `{{APP}}`, `{{FEATURE}}`, `{{RUNTIME}}`
  (node|deno|bun|browser) and `{{MODE}}` (cli|api|ui|library) — the same
  prompt now fits any project without rewriting the rules.
- **Contract first:** public types and the typed error union are written
  before any logic.
- **Invariant first:** the prompt demands one named invariant the code must
  never break, plus the test that proves it.
- **Worked example inside the prompt:** a token-bucket rate limiter whose
  invariant is "tokens never drop below zero", so the shape of a good
  answer is visible before the model starts.

## The formula

> You are a senior TypeScript engineer. Ship {{APP}} — {{FEATURE}} — on
> {{RUNTIME}} (node|deno|bun|browser) as a {{MODE}} (cli|api|ui|library) in
> one clean pass. CONTRACT FIRST: write the public types and the typed error
> union before any logic, then state the one invariant the code must never
> break and the test that proves it. NON-NEGOTIABLE: strict mode plus
> noUncheckedIndexedAccess; no any, no casts, no @ts-ignore,
> no @ts-expect-error, no non-null assertion, no empty catch — every failure
> is a typed Result<T, E> or a named error. TESTS FIRST: one test per happy
> path, edge case and failure mode; each test fails before the code exists
> and passes after. GATES: npm run typecheck && npm run lint && npm test &&
> npm run build must all pass; a failing gate means fix the code, never
> loosen the gate. DONE means: paste the four gate outputs, the test count
> and the invariant test name as proof. Until then it is not shipped.
> Example: {{APP}}=rate-limiter, {{FEATURE}}=token bucket, invariant: tokens
> never drop below zero. Swap only the four slots to reuse it anywhere.

## Run it

```sh
python3 main.py            # prints the formula
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # also writes entry.txt
```

`main.py` is deterministic (two runs are byte-identical) and self-checks the
formula: at most 1,100 characters, all four slots present, no TODOs or
placeholders, and the entry file reads back exactly what was printed.

## License

MIT — see [LICENSE](LICENSE).
