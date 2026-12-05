# Question 11: Missing Number
# Question
# Given an array nums containing n distinct numbers in the range [0, n], return the only number in the
# range that is missing from the array.
# Constraints: n == nums.length, 1 <= n <= 10⁴ , 0 <= nums[i] <= n, all numbers are
# unique. Example 1: nums = [3,0,1] → 2
# Example 2: nums = [0,1] → 2
# Example 3: nums = [9,6,4,2,3,5,7,0,1] → 8

def missingNumber(nums):
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    return expected_sum - sum(nums)






print(missingNumber([3, 0, 1]))                           # 2
print(missingNumber([9,6,4,2,3,5,7,0,1]))                 # 8
