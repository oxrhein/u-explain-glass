"""Five Seconds to Explain the Glass - make.fun entry.

Writes the single sentence a house cat says in its own defence after
knocking a glass off the table, to entry.txt. Stdlib only, no network,
deterministic.
"""

import os

# One sentence, 128 characters. The gate (RULES.txt) allows 1-200.
# Cat logic, zero remorse: the glass was trespassing on the cat's
# sunbeam, so the cat evicted it. The twist lands on the last words.
LINE = "It was sitting on the exact spot where the sun hits at 4 p.m., so technically it was trespassing on my sunbeam and I evicted it."

# Enforce the gate locally: a line outside 1-200 characters is refused.
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
