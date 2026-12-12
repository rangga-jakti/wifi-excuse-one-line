"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

One line, at most 200 characters, in the router's own voice.
Python 3.13, standard library only, no network.
"""

LINE = "Sorry, I saw 14 devices, one microwave, and your neighbour streaming in 4K, so I chose peace."


def main():
    assert len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "line must not contain a newline"
    print(LINE)


if __name__ == "__main__":
    main()
