from solution import solution

# --- Normal cases: the ones you'd think of first ---
assert solution([1, 2, 2, 3]) == 2
assert solution([4, 4, 7, 7, 7]) == 7

# --- Single element ---
assert solution([5]) == 5

# --- All the same item ---
assert solution([9, 9, 9]) == 9

# --- Edge case: empty list ---
# There is no "most frequent" item, so we defined the answer as None.
# If your code crashed here instead, that's the bug self-testing catches.
assert solution([]) is None

# --- Edge case: a tie ---
# [1, 1, 2, 2] -> both appear twice. We defined the answer as the item
# that reached the highest count FIRST (1, since it was counted first).
# The real lesson: you have to DECIDE what the right answer is on a tie.
assert solution([1, 1, 2, 2]) == 1

print("All tests passed")
