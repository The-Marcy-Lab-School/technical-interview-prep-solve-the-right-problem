def solution(items):
    # Plain English:
    # Go through the list and keep a tally of how many times each item shows up.
    # Then return whichever item has the highest tally.

    # Edge case: an empty list has no "most frequent" item. We return None.
    if not items:
        return None

    counts = {}
    for item in items:
        # Add to this item's tally (start at 0 if we haven't seen it yet).
        counts[item] = counts.get(item, 0) + 1

    # Find the item with the highest tally.
    # On a tie, max() returns the first item that reached that highest count,
    # following the order they were first counted.
    best_item = None
    best_count = 0
    for item, count in counts.items():
        if count > best_count:
            best_count = count
            best_item = item

    return best_item


if __name__ == "__main__":
    # Quick manual check
    print(solution([1, 2, 2, 3]))      # 2
    print(solution([5]))               # 5
    print(solution([4, 4, 7, 7, 7]))   # 7
    print(solution([]))                # None
    print(solution([1, 1, 2, 2]))      # 1 (tie -> first to reach the count)
