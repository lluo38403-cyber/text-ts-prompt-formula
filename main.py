"""Entry generator: one-shot TypeScript prompt formula."""

import os

ENTRY = """ROLE: You are a senior TypeScript engineer shipping production code in one pass. BUILD: a complete [APP] for [USER] using [STACK]; TypeScript strict, no any, no as casts, no @ts-ignore, no eslint-disable; every function typed, every external input validated at the boundary. ERRORS: handle every failure explicitly — Result/try-catch with typed errors, no silent catch, no unhandled promise. TESTS: write [N] tests covering happy path, edge cases, and each error branch; all must pass. GATES: npm run build and npm run lint must exit 0 with zero warnings before you stop. SELF-CHECK: re-read your diff, run the app end-to-end, and list every check you ran with its result. PROOF: end with a DELIVERY section — files changed, commands run, test results, and any known limitation. If any gate fails, fix it and re-run; never ship a failing build."""


def build_entry():
    return ENTRY


def main():
    os.makedirs("/output", exist_ok=True)
    text = build_entry()
    if not text.strip():
        raise SystemExit("empty entry")
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"entry written: {len(text)} chars")


if __name__ == "__main__":
    main()
