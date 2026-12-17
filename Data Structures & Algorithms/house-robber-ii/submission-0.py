class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    def helper(self, nums):
        prev1 = 0
        prev2 = 0

        for num in nums:
            curr = max(prev1 + num , prev2)
            prev1,prev2 = prev2, curr

        return prev2