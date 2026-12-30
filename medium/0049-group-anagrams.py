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
