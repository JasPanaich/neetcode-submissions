class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        max_sum = nums[0]
        min_sum = nums[0]
        cur_sum = 0
        cur_min = 0
        total = 0

        for num in nums:
            # Kadane for max
            if cur_sum < 0:
                cur_sum = 0
            
            cur_sum += num

            max_sum = max(cur_sum, max_sum)

            # Kadane for min
            if cur_min > 0:
                cur_min = 0

            cur_min += num

            min_sum = min(cur_min, min_sum)

            total += num


        # If all negative case
        if max_sum < 0:
            return max_sum
        
        
        return max(max_sum, total - min_sum)
        