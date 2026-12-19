class Solution:
    def differenceOfSum(self, nums: List[int]) -> int:
        sum1, sum2, n = 0, 0, len(nums)
        for i in range(n):
            sum1 += nums[i]
            while nums[i] != 0:
                sum2 += nums[i] % 10
                nums[i] //= 10
        return abs(sum1 - sum2)