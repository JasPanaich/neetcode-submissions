class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Start pointers as begining and end
        l = 0
        r = len(numbers) - 1

        # Keep moving pointersr until they meet

        while l < r:
            if (numbers[l] + numbers[r] > target):
                r -= 1
            elif (numbers[l] + numbers[r] < target):
                l += 1
            else:
                # Target found, but add 1 to make it 0th indexed
                return [l + 1, r + 1]

            