# Question 38: Container With Most Water
# Question
# You are given an integer array height of length n. Find two lines such that the container formed
# between them holds the maximum amount of water. Formula Used: Area = (right index −
# left index) × min(height[left], height[right])
# Constraints: 2 ≤ n ≤ 10⁵ , 0 ≤ height[i] ≤ 10⁴
# Example 1: [1,8,6,2,5,4,8,3,7] → 49
# Example 2: [1,1] → 1
# Example 3: [4,3,2,1,4] → 16

def maxArea(height):
    left, right = 0, len(height) - 1
    max_area = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        max_area = max(max_area, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return max_area

print(maxArea([1,8,6,2,5,4,8,3,7])) # 49
