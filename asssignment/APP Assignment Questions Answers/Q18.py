# Question 18: Maximum Product Subarray
# Question
# Given an integer array nums, find a subarray that has the largest product, and return the product. The
# test cases are generated so that the answer will fit in a 32-bit integer.
# Constraints: 1 <= nums.length <= 2 * 10⁴ , -10 <= nums[i] <= 10
# Example 1: nums = [2,3,-2,4] → 6
# Example 2: nums = [-2,0,-1] → 0

def maxProduct(nums):
    cur_max = cur_min = ans = nums[0]

     for num in nums[1:]:
         candidates = (num, cur_max * num, cur_min * num)
         cur_max = max(candidates)
         cur_min = min(candidates)
         ans = max(ans, cur_max)

     return ans

print(maxProduct([2, 3, -2, 4])) # 6
print(maxProduct([-2, 0, -1]))   # 0
