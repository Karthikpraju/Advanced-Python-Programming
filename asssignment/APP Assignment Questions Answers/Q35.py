# Question 35: Trapping Rain Water
# Question
# You are given an array height of n non-negative integers where each value represents the height of a
# bar of width 1. After raining, water gets trapped between the bars. Compute the total amount of water
# that can be trapped.
# Constraints: 1 <= n <= 2 * 10⁴ , 0 <= height[i] <= 10⁵
# Example 1: height = [0,1,0,2,1,0,1,3,2,1,2,1] → 6
# Example 2: height = [4,2,0,3,2,5] → 9

def trap(height):
    left, right = 0, len(height) - 1
    left_max = right_max = water = 0

     while left < right:
         if height[left] < height[right]:
             left_max = max(left_max, height[left])
             water += left_max - height[left]
             left += 1
         else:
             right_max = max(right_max, height[right])
             water += right_max - height[right]
             right -= 1

     return water

print(trap([0,1,0,2,1,0,1,3,2,1,2,1])) # 6
print(trap([4,2,0,3,2,5]))             # 9
