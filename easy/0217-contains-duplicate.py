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
