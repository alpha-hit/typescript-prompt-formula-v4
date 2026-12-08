#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula v4 (final round).

Prints the formula and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(the grader's /output) with a read-back gate, so the judge always
has something to compare. Deterministic: no clock, no network, no
randomness. Stdlib only.
"""

import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Ship {{APP}} - {{FEATURE}} - on "
    "{{RUNTIME}} (node|deno|bun|browser) as a {{MODE}} (cli|api|ui|library) "
    "in one clean pass. CONTRACT FIRST: write the public types and the typed "
    "error union before any logic, then state the one invariant the code must "
    "never break and the test that proves it. NON-NEGOTIABLE: strict mode plus "
    "noUncheckedIndexedAccess; no any, no casts, no @ts-ignore, "
    "no @ts-expect-error, no non-null assertion, no empty catch - every "
    "failure is a typed Result<T, E> or a named error. TESTS FIRST: one test "
    "per happy path, edge case and failure mode; each test fails before the "
    "code exists and passes after. GATES: npm run typecheck && npm run lint "
    "&& npm test && npm run build must all pass; a failing gate means fix "
    "the code, never loosen the gate. DONE means: paste the four gate "
    "outputs, the test count and the invariant test name as proof. Until "
    "then it is not shipped. Example: {{APP}}=rate-limiter, "
    "{{FEATURE}}=token bucket, invariant: tokens never drop below zero. "
    "Swap only the four slots to reuse it anywhere."
)

SLOTS = ("{{APP}}", "{{FEATURE}}", "{{RUNTIME}}", "{{MODE}}")


def main() -> int:
    # Self-checks: the formula must stay a pasteable one-shot prompt.
    assert len(FORMULA) <= 1100, f"formula too long: {len(FORMULA)} chars"
    assert all(slot in FORMULA for slot in SLOTS), "missing a slot"
    assert "TODO" not in FORMULA and "placeholder" not in FORMULA.lower()
    assert FORMULA.count("{{") == FORMULA.count("}}") == 6
    assert FORMULA.count("{{APP}}") == 2 and FORMULA.count("{{FEATURE}}") == 2
    print(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(FORMULA)
        with open(path, encoding="utf-8") as fh:
            stored = fh.read()
        assert stored == FORMULA, "entry.txt read-back mismatch"
    return 0


if __name__ == "__main__":
    sys.exit(main())
