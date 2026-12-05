# Question 17: Merge Intervals
# Question
# Given an array of intervals where intervals[i] = [startᵢ, endᵢ], merge all overlapping
# intervals, and return an array of the non-overlapping intervals that cover all the intervals in the input.
# Constraints: 1 <= intervals.length <= 10⁴ , intervals[i].length == 2, 0 <= startᵢ
# <= endᵢ <= 10⁴
# Example 1: [[1,3],[2,6],[8,10],[15,18]] → [[1,6],[8,10],[15,18]]
# Example 2: [[1,4],[4,5]] → [[1,5]]
# Example 3: [[4,7],[1,4]] → [[1,7]]

def merge(intervals):
    intervals.sort(key=lambda x: x[0])






     merged = [intervals[0]]

     for start, end in intervals[1:]:
         if start <= merged[-1][1]:
             merged[-1][1] = max(merged[-1][1], end)
         else:
             merged.append([start, end])

     return merged

print(merge([[1,3],[2,6],[8,10],[15,18]])) # [[1, 6], [8, 10], [15, 18]]
