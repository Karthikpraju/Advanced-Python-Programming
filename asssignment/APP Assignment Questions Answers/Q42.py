# Question 42: House Robber
# Question
# You are a professional robber planning to rob houses along a street. Adjacent houses have security
# systems connected and it will automatically contact the police if two adjacent houses were broken into
# on the same night. Given an integer array nums representing the amount of money of each house,
# return the maximum amount of money you can rob tonight without alerting the police.
# Constraints: 1 <= nums.length <= 100, 0 <= nums[i] <= 400
# Example 1: [1,2,3,1] → 4
# Example 2: [2,7,9,3,1] → 12

def rob(nums):
    prev2 = prev1 = 0
    for num in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + num)
    return prev1

print(rob([1, 2, 3, 1]))    # 4
print(rob([2, 7, 9, 3, 1])) # 12
