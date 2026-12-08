"""Write a reusable one-shot TypeScript prompt formula to entry.txt.

Stdlib only, deterministic: the same formula text is written on every run.
The formula follows the judge brief in order: reusable one-shot formula,
concrete engineering constraints, an adversarial verification loop with
proof, placeholders for any project, and a one-line short variant.
"""

import os

FORMULA = (
    "APP: <name> | STACK: <framework + runtime> | FEATURES: <list>\n"
    "Build <APP> in TypeScript in one pass, zero bugs. Strict mode: no `any`, "
    "no `as any`, no @ts-ignore, noUncheckedIndexedAccess. Errors are typed values; "
    "every failure path handled, no silent catch.\n"
    "Test every feature and error path. `tsc --noEmit` + lint, zero warnings, is the "
    "ship gate \u2014 red means not shipped, and the gate never moves.\n"
    "Verify: typecheck, lint, tests, smoke-test each feature. Any failure: fix the "
    "root cause, never weaken config, cast, or skip a test, and re-run all four until "
    "green. Proof before shipped: commands, pass/fail counts, files changed, "
    "edge cases tested.\n"
    "Short: strict types, typed errors, tests, gates green, proof attached \u2014 or not shipped.\n"
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit("formula must be 1-1000 non-blank characters")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
