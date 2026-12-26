# SPDX-License-Identifier: MIT
# Run-length decoder: split counts with letters as spaces, take letters by
# deleting digits, then join cached letter runs for counts up to 60.
from os import listdir, open, read, write
from operator import mul

name = listdir("/input")[0]
data = read(open("/input/" + name, 0), 800001)
if len(data) < 1024:
    out = []
    letter = 97
    count = 0
    for b in data:
        if b > 57:
            if count:
                out.append(bytes((letter,)) * count)
            letter = b
            count = 0
        elif b >= 48:
            count = count * 10 + b - 48
    if count:
        out.append(bytes((letter,)) * count)
    out = b"".join(out)
else:
    runs = (None,) * 97 + tuple(
        tuple(map(mul, [bytes((l,))] * 61, range(61))) for l in range(97, 123)
    ) + (None,) * 133
    get = dict(zip(b"1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 "
                   b"23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 "
                   b"42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60"
                   .split(), range(1, 61))).get
    letters = data.translate(None, b"0123456789\n")
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)).split()
    out = b"".join([runs[l][n] if (n := get(c)) else runs[l][1] * int(c)
                    for l, c in zip(letters, counts)])
fd = open("/output/" + name[:-2] + "out", 577, 0o666)
if len(out) < 1024:
    write(fd, out + b"\n")
else:
    done = write(fd, out)
    while done < len(out):
        done += write(fd, memoryview(out)[done:])
    write(fd, b"\n")
