"""Check the centered Gaussian differences by the q-Pascal recurrence."""
from functools import cache


@cache
def gaussian(k, width):
    if not k or not width:
        return (1,)
    # [k+w choose k] = [k+w-1 choose k-1] + q^k [k+w-1 choose k].
    row = list(gaussian(k-1, width)) + [0]*width
    for i, a in enumerate(gaussian(k, width-1), k):
        row[i] += a
    return tuple(row)


def check_width(k, width):
    d = k-2
    top = gaussian(k, width)
    tested = 0
    for smaller_width in range(k*width//d+1):
        twice_shift = k*width - d*smaller_width
        if twice_shift % 2:
            continue
        shift = twice_shift//2
        candidate = list(top)
        for j, x in enumerate(gaussian(d, smaller_width), shift):
            candidate[j] -= x
        assert candidate == candidate[::-1]
        middle = len(candidate)//2
        good = min(candidate) >= 0 and all(candidate[j] >= candidate[j-1] for j in range(1,middle+1))
        assert good == (shift!=1), (k, width, smaller_width)
        tested += 1
    return tested


if __name__ == "__main__":
    count = sum(check_width(k,w) for k in range(5,13) for w in (48,95))
    print(f"Verified all {count} admissible triples for k=5..12 and widths 48 and 95.")
