class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Edge case if two or less
        if len(nums) <= 2:
            return len(nums)

        # Start at 2, since first two elements dont change
        
        l = 2
        

        for r in range(2, len(nums)):
            if nums[r] != nums[l - 2]:
                nums[l] = nums[r]
                l += 1
            
        return l

        