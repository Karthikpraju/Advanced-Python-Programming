# Question 22: Midpoint of Line Segment
# Question
# You are given the coordinates of two endpoints of a line segment: (x₁ , y₁ ) and (x₂ , y₂ ). Your task
# is to compute the midpoint of the line segment. Return the midpoint as a pair of coordinates (mx,
# my).
# Constraints: −10⁴ ≤ x₁ , y₁ , x₂ , y₂ ≤ 10⁴
# Example 1: (0,0) and (4,4) → (2,2)
# Example 2: (1,3) and (5,7) → (3,5)
# Example 3: (-2,4) and (2,0) → (0,2)

def midpoint(x1, y1, x2, y2):
    mx = (x1 + x2) / 2
    my = (y1 + y2) / 2
    return (mx, my)







print(midpoint(0, 0, 4, 4)) # (2.0, 2.0)
print(midpoint(-2, 4, 2, 0)) # (0.0, 2.0)
