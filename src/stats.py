def mean(values):
    if not values:
        raise ValueError("mean of empty list")
    return sum(values) / len(values)


def median(values):
    if not values:
        raise ValueError("median of empty list")

    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def mode(values):
    if not values:
        raise ValueError("mode of empty list")

    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    highest = max(counts.values())
    return min(value for value, count in counts.items() if count == highest)


def stdev(values):
    if not values:
        raise ValueError("stdev of empty list")

    avg = sum(values) / len(values)
    return (sum((x - avg) ** 2 for x in values) / len(values)) ** 0.5
