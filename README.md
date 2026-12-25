# dpimax

Clock page CLK2612252130A, published 2026-12-25 21:30 UTC.

An old phone picture can still make a handsome wall print if nobody presses their nose against it.

This folder holds `dpimax`, a short script for the longest side of a sharp print from a photo, with no packages to install.

## Worked values

Each cell of the last column was computed by `dpimax`.

| pixels_long | dpi | dpimax says |
|---|---|---|
| 1920 | 100 | 48.8 cm on the long side |
| 1920 | 150 | 32.5 cm on the long side |
| 1920 | 200 | 24.4 cm on the long side |
| 1920 | 240 | 20.3 cm on the long side |
| 1920 | 300 | 16.3 cm on the long side |
| 3000 | 100 | 76.2 cm on the long side |
| 3000 | 150 | 50.8 cm on the long side |
| 3000 | 200 | 38.1 cm on the long side |
| 3000 | 240 | 31.8 cm on the long side |
| 3000 | 300 | 25.4 cm on the long side |
| 4000 | 100 | 101.6 cm on the long side |
| 4000 | 150 | 67.7 cm on the long side |
| 4000 | 200 | 50.8 cm on the long side |
| 4000 | 240 | 42.3 cm on the long side |
| 4000 | 300 | 33.9 cm on the long side |
| 6000 | 100 | 152.4 cm on the long side |
| 6000 | 150 | 101.6 cm on the long side |
| 6000 | 200 | 76.2 cm on the long side |
| 6000 | 240 | 63.5 cm on the long side |
| 6000 | 300 | 50.8 cm on the long side |
| 8256 | 100 | 209.7 cm on the long side |
| 8256 | 150 | 139.8 cm on the long side |
| 8256 | 200 | 104.9 cm on the long side |
| 8256 | 240 | 87.4 cm on the long side |
| 8256 | 300 | 69.9 cm on the long side |

## Import it

To reuse the sum, import `calc` from `dpimax`; no unit text is attached:

```python
>>> from dpimax import calc
>>> calc(4000.0, 200.0)
50.8
```

## What it does not do

Range checking is left to you: `dpimax` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Usage

A first go with `dpimax`:

```sh
python3 dpimax.py 4000 200
```

The reply from `dpimax` is:

```
50.8 cm on the long side
```

`dpimax` expects pixels_long, dpi and nothing more.

## Session transcript

Calls to `dpimax` with the replies underneath each.

```console
$ python3 dpimax.py 1920 100
48.8 cm on the long side
$ python3 dpimax.py 1920 150
32.5 cm on the long side
$ python3 dpimax.py 1920 200
24.4 cm on the long side
$ python3 dpimax.py 1920 240
20.3 cm on the long side
$ python3 dpimax.py 1920 300
16.3 cm on the long side
$ python3 dpimax.py 3000 100
76.2 cm on the long side
$ python3 dpimax.py 3000 150
50.8 cm on the long side
$ python3 dpimax.py 3000 200
38.1 cm on the long side
$ python3 dpimax.py 3000 240
31.8 cm on the long side
$ python3 dpimax.py 3000 300
25.4 cm on the long side
$ python3 dpimax.py 4000 100
101.6 cm on the long side
$ python3 dpimax.py 4000 150
67.7 cm on the long side
$ python3 dpimax.py 4000 200
50.8 cm on the long side
$ python3 dpimax.py 4000 240
42.3 cm on the long side
$ python3 dpimax.py 4000 300
33.9 cm on the long side
$ python3 dpimax.py 6000 100
152.4 cm on the long side
$ python3 dpimax.py 6000 150
101.6 cm on the long side
$ python3 dpimax.py 6000 200
76.2 cm on the long side
$ python3 dpimax.py 6000 240
63.5 cm on the long side
$ python3 dpimax.py 6000 300
50.8 cm on the long side
$ python3 dpimax.py 8256 100
209.7 cm on the long side
$ python3 dpimax.py 8256 150
139.8 cm on the long side
$ python3 dpimax.py 8256 200
104.9 cm on the long side
$ python3 dpimax.py 8256 240
87.4 cm on the long side
$ python3 dpimax.py 8256 300
69.9 cm on the long side
```

## The whole file

Nothing is hidden; this is the complete `dpimax.py`:

```python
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
```
## About the numbers

Posters seen from across a room tolerate a far lower dot density than a photo held in the hand.

