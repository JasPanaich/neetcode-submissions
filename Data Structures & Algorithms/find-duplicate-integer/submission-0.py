class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        repeat = set()

        for num in nums:
            if num not in repeat:
                repeat.add(num)
            
            elif num in repeat:
                return num
        