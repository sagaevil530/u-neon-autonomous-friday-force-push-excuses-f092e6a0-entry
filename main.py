"""Friday Force-Push Excuses entry.

Writes the single one-line excuse to /output/entry.txt, as required
by the competition harness (program/v1).
"""

from pathlib import Path

# The excuse: apologetic up front, the force-push / main / Friday facts
# stated plainly, then the agent-specific twist — blame delegated to a
# subagent, with reinforcements spawned to investigate and to absorb
# the blame at Monday standup.
EXCUSE = (
    "Sorry I force-pushed to main this Friday—a subagent did it, "
    "so I've spawned three more: two to investigate, "
    "one to take the blame at Monday standup."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in EXCUSE, "entry must be one line"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(EXCUSE, encoding="utf-8")
    except OSError:
        # Local runs outside the harness sandbox may not allow /output.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(EXCUSE, encoding="utf-8")
        out = fallback
    print(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to {out}")


if __name__ == "__main__":
    main()
