# 242. Valid Anagram

- **Difficulty:** Easy
- **Pattern:** Hash Map (frequency counting)
- **LeetCode:** https://leetcode.com/problems/valid-anagram/

## Problem (plain words)

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s` —
meaning `t` uses exactly the same characters, each the same number of
times, just possibly in a different order. Otherwise return `false`.

- `s = "anagram"`, `t = "nagaram"` → `true`
- `s = "rat"`, `t = "car"` → `false`

## Approach

Two strings are anagrams exactly when every character appears the same
number of times in both. So count character frequencies instead of
comparing positions:

1. If the lengths differ, they cannot be anagrams — return `false` early.
2. Count how many times each character appears in `s`, stored in a hash map.
3. Walk through `t` and spend one count for each character. If a character
   has no count left to spend, `t` uses it more times than `s` does —
   return `false`.
4. If every character of `t` spends a count successfully, the frequencies
   match exactly — return `true`.

Example: `s = "anagram"` gives counts `{a: 3, n: 1, g: 1, r: 1, m: 1}`.
Spending them on `t = "nagaram"` brings every count down to zero, so the
answer is `true`.

Sorting both strings and comparing also works, but costs O(n log n) time.
Counting is a single linear pass over each string.

## Solution

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Anagrams must have the same length.
        if len(s) != len(t):
            return False

        counts = {}

        # Count how many times each character appears in s.
        for char in s:
            counts[char] = counts.get(char, 0) + 1

        # Spend those counts on the characters of t.
        for char in t:
            if counts.get(char, 0) == 0:
                return False
            counts[char] -= 1

        # Every count was spent exactly, so the strings match.
        return True
```

## Complexity

- **Time:** O(n) — one pass over each string, O(1) average map operations
- **Space:** O(k), where k is the number of distinct characters
  (at most 26 for lowercase English letters, so effectively O(1))

## What I learned

When order does not matter but counts do, frequency counting with a hash
map is the tool. Contains Duplicate asked "have I seen this?" (a set);
this problem asks "how many times have I seen this?" (a map of counts).
Spotting whether a problem needs existence or frequency decides between
the two. The early length check is also a cheap guard that rejects
impossible cases before doing any real work.
