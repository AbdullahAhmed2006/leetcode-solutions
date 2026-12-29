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
