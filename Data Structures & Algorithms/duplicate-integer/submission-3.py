class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        looked = set()
        for num in nums:
            if num in looked:
                return True
            looked.add(num)
        return False