# Question 44: Rotate Image
# Question
# You are given an n x n 2D matrix representing an image, rotate the image by 90 degrees (clockwise)
# in-place. DO NOT allocate another 2D matrix.
# Constraints: 1 <= n <= 20, -1000 <= matrix[i][j] <= 1000
# Example 1: [[1,2,3],[4,5,6],[7,8,9]] → [[7,4,1],[8,5,2],[9,6,3]]
# Example 2: [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]] →
# [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

def rotate(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:
        row.reverse()
