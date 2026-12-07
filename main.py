#!/usr/bin/env python3
# your-cats-name — make.fun entry
# "Your Cat's Name and Why It's Called That: One Line"
# (u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
#
# The whole entry is a single line of plain text: the cat's name, and the
# real reason behind it. This program prints exactly that one line, the
# same line on every run — no randomness, no clock, no input, no network.
# Short and honest, the way the brief asks.

LINE = "Tax — because he takes a cut of everything: your food, your chair, your sleep, and gives nothing back."


def main():
    # The brief demands exactly one line of plain text — enforce it
    # rather than trusting the constant by eye.
    assert "\n" not in LINE, "entry must print exactly one line"
    print(LINE)


if __name__ == "__main__":
    main()
