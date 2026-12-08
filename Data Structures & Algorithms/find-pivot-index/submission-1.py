class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixSum = [0] * (len(nums) + 1) # Fill list with 0's
        for i in range(len(nums)):
            # Each slot holds the running total so far
            prefixSum[i + 1] = prefixSum[i] + nums[i]

        
        # Check each index against possible pivot
        for i in range (len(nums)):
            leftSum = prefixSum[i]
            rightSum = prefixSum[len(nums)] - prefixSum[i+1]
            if leftSum == rightSum:
                return i
        
        return -1 


        