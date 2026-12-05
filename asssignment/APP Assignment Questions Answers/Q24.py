# Question 24: Closest Pair of Points
# Question
# You are given a list of n points in a 2D plane, where each point is represented as (x, y). Your task is to
# determine the minimum Euclidean distance between any two distinct points. Return the minimum
# distance between any pair of points.
# Constraints: 2 ≤ n ≤ 10⁴ , −10⁴ ≤ x, y ≤ 10⁴
# Example 1: [(0,0), (1,1)] → √2
# Example 2: [(1,1), (2,2), (5,5)] → √2
# Example 3: [(0,0), (3,4), (6,8)] → 5

import math

def closest_pair(points):






     pts = sorted(points)

     def dist(p1, p2):
         return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

     def solve(p_list):
         n = len(p_list)
         if n <= 3:
             return min(dist(p_list[i], p_list[j])
                         for i in range(n) for j in range(i + 1, n))
         mid = n // 2
         mid_x = p_list[mid][0]
         d = min(solve(p_list[:mid]), solve(p_list[mid:]))

        strip = sorted([p for p in p_list if abs(p[0] - mid_x) < d],
key=lambda p: p[1])
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                 if strip[j][1] - strip[i][1] >= d:
                     break
                 d = min(d, dist(strip[i], strip[j]))
        return d

     return solve(pts)

print(closest_pair([(0,0), (3,4), (6,8)])) # 5.0
