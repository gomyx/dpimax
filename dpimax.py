#!/usr/bin/env python3
"""dpimax: longest side of a sharp print from a photo."""
import sys


def calc(pixels_long, dpi):
    """dpimax takes pixels_long, dpi."""
    return round(pixels_long/dpi*2.54, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: dpimax.py pixels_long dpi")
    dpimax_in = [float(x) for x in sys.argv[1:]]
    print(calc(*dpimax_in), "cm on the long side")
