# 217. Contains Duplicate

- **Difficulty:** Easy
- **Pattern:** Hash Set
- **LeetCode:** https://leetcode.com/problems/contains-duplicate/

## Problem (plain words)

Given an integer array `nums`, return `true` if any value appears at least
twice, and `false` if every value is distinct.

- `[1, 2, 3, 1]` → `true` (1 appears twice)
- `[1, 2, 3, 4]` → `false` (all values are distinct)
- `[1, 1, 1, 3, 3, 4, 3, 2, 4, 2]` → `true`

## Approach

Walk through the array once and remember every number already seen in a
hash set. For each number, first ask the set: "have I seen this before?"
Set lookup is O(1) on average, so:

- If the number is already in the set, a duplicate exists — return `true`
  immediately, without scanning the rest of the array.
- Otherwise, add it to the set and move on.

If the whole array is scanned without a repeat, return `false`.

Example walk-through with `[1, 2, 3, 1]`: 1, 2 and 3 are new, so they go
into the set `{1, 2, 3}`. The second 1 is already in the set, so the answer
is `true`.

This beats the brute-force approach of comparing every pair of numbers,
which takes O(n²) time. Sorting first and checking neighbours also works
in O(n log n) time with less extra memory, but the set approach is faster.

## Solution

```python
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for num in nums:
            # If we have already seen this number, a duplicate exists.
            if num in seen:
                return True
            seen.add(num)

        # Every number was unique.
        return False
```

## Complexity

- **Time:** O(n) — one pass, with O(1) average set lookup and insert
- **Space:** O(n) — in the worst case the set holds every number

## What I learned

When a problem asks "have I seen this before?", a hash set answers it in
O(1). The trade-off is memory: spending O(n) extra space buys a jump from
O(n²) brute force to O(n). This is the same family as Two Sum, where a hash
map remembers values seen so far — spotting the "seen before" question is
the cue to reach for a hash-based structure.
