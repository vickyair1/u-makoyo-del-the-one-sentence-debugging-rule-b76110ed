"""Emit the one-sentence debugging rule.

Running this module writes the rule, unchanged and with no trailing
newline, to ``/output/entry.txt`` for the make.fun entry check.
"""

from pathlib import Path

RULE_TEXT = (
    "Bisect to the first value that breaks an assumption you never checked "
    "and debug only there, because every error after it is just that one "
    "echoing downstream."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> str:
    assert text.strip(), "rule text must not be blank"
    assert len(text) <= 200, "rule text must be at most 200 characters"
    assert text.count(".") == 1 and text.endswith("."), (
        "rule text must be a single sentence"
    )
    return text


def emit_rule() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(RULE_TEXT), encoding="utf-8")


if __name__ == "__main__":
    emit_rule()
