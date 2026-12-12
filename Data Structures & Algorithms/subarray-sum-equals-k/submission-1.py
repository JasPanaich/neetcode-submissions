class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        curSum = 0
        # Running total of elements seen
        prefix_sums = {0:1} # Empty prefix starts with 0 so it can handle subarrays that start from index 0

        
        for num in nums:
            curSum += num # Record of running totals seen
            diff = curSum - k # Moves one element forward and updates the running total.

            # Count subarrays ending here with sum k
            res += prefix_sums.get(diff, 0) 
            # Looks up how many times you've seen that earlier tota
            prefix_sums[curSum] = 1 + prefix_sums.get(curSum, 0)

        return res

        