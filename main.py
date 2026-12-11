"""One honest, checkable line on Bitcoin and AI agents in 2027."""

from pathlib import Path

ENTRY = (
    "I'd put 60% on this: by Dec 31, 2027, a major AI assistant will let "
    "agents spend Bitcoin via Lightning, but only from capped "
    "human-approved budgets, never with unrestricted keys of their own."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the entry unchanged if it satisfies the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
