"""Write the one line entry to the output file."""

from pathlib import Path

ENTRY = (
    "I only meant to smell the last Christmas cookie, "
    "but it leaned in first and things escalated."
)
EXPECTED_LENGTH = 93


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH:
        raise ValueError(
            f"Entry length {len(ENTRY)} does not match {EXPECTED_LENGTH}"
        )
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("Entry must be a single non empty line")

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
