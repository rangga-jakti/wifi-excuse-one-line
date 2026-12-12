"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

A tiny deterministic entry: the router speaks for itself, in one line,
with no network access and nothing read from disk. Python 3.13,
standard library only.
"""

EXCUSE = (
    "I read the message you typed, deleted, and retyped at 2:14 a.m. "
    "Dropping the connection was the kindest edit."
)


def main() -> None:
    assert len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} characters, over the 200 limit"
    assert "\n" not in EXCUSE, "excuse must stay on a single line"
    assert EXCUSE.startswith("I read the message"), "router must confess it was watching"
    print(EXCUSE)


if __name__ == "__main__":
    main()
