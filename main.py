"""Write one excuse for missing a 9 AM call.

The line is stored in the entry output file, preferring the shared
/output directory when it is writable.
"""

from pathlib import Path

EXCUSE = (
    "Sorry — I was on a 9 AM call, just not ours: I gave my update "
    "to strangers, and they politely took notes."
)


def output_candidates() -> tuple[Path, Path]:
    """Return output locations in order of preference."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def save_excuse() -> Path:
    """Write the excuse to the best available output location."""
    for candidate in output_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(EXCUSE + "\n", encoding="utf-8")
        except OSError:
            continue
        return candidate
    raise OSError("no writable output location found")


if __name__ == "__main__":
    save_excuse()
