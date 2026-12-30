# 49. Group Anagrams

- **Difficulty:** Medium
- **Pattern:** Hash Map (frequency signature as key)
- **LeetCode:** https://leetcode.com/problems/group-anagrams/

## Problem (plain words)

Given an array of strings, group together the words that are anagrams of
each other — same characters, same counts, different order. Return the
groups in any order.

- `["eat", "tea", "tan", "ate", "nat", "bat"]`
  → `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`
- `[""]` → `[[""]]`
- `["a"]` → `[["a"]]`

## Approach

Valid Anagram (242) taught that two words are anagrams exactly when their
character counts match. Grouping is the same idea applied many times:
give every word a **signature** — its character counts — and put words
with the same signature in the same bucket.

1. For each word, count its 26 lowercase letters into a list, e.g.
   `"eat"` → one `a`, one `e`, one `t`, zeros elsewhere.
2. Freeze that list as a tuple so it can be a dictionary key.
3. Append the word to the bucket for that key in a hash map.
4. Return all the buckets.

`"eat"`, `"tea"` and `"ate"` all produce the same signature, so they land
in one group. `"tan"` and `"nat"` share another. `"bat"` is alone.

The simpler alternative is using the sorted word as the key
(`"eat"` → `"aet"`), which costs O(k log k) per word for sorting. The
count signature avoids sorting entirely.

## Solution

```python
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            # Build the word's signature: how many times each of the
            # 26 lowercase letters appears. Anagrams share a signature.
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord("a")] += 1

            # Lists cannot be dictionary keys, so freeze it as a tuple.
            groups[tuple(counts)].append(word)

        return list(groups.values())
```

## Complexity

- **Time:** O(n · k), where n is the number of words and k the length of
  the longest word — each character is counted once
- **Space:** O(n · k) — every word is stored once in its group, plus one
  26-count signature per group

## What I learned

Grouping problems are solved by finding a **key that is equal exactly for
items that belong together**, then bucketing by that key in a hash map.
Here the key is the frequency signature from Valid Anagram, reused as a
dictionary key instead of a yes/no check. The same trick appears whenever
items must be grouped by some canonical form: sort it, count it, or
normalize it, then let the hash map do the grouping.
