# Question 8: Merge Triplets to Form Target Triplet
# Question
# A triplet is an array of three integers. You are given a 2D integer array triplets, where
# triplets[i] = [aᵢ, bᵢ, cᵢ] describes the iᵗʰ triplet. You are also given an integer array
# target = [x, y, z] that describes the triplet you want to obtain.
# To obtain target, you may apply the following operation on triplets any number of times (possibly
# zero):
#    Choose two indices (0-indexed) i and j (i != j) and update triplets[j] to become
#      [max(aᵢ, aⱼ), max(bᵢ, bⱼ), max(cᵢ, cⱼ)].
# Return true if it is possible to obtain the target triplet [x, y, z] as an element of triplets, or
# false otherwise.
# Constraints: 1 <= triplets.length <= 10⁵ , triplets[i].length == target.length
# == 3, 1 <= aᵢ, bᵢ, cᵢ, x, y, z <= 1000
# Example 1: triplets = [[2,5,3],[1,8,4],[1,7,5]], target = [2,7,5] → true
# Example 2: triplets = [[3,4,5],[4,5,6]], target = [3,2,5] → false
# Example 3: triplets = [[2,5,3],[2,3,4],[1,2,5],[5,2,3]], target = [5,5,5] →
# true

def mergeTriplets(triplets, target):
    x, y, z = target
    found_x = found_y = found_z = False

     for a, b, c in triplets:
         if a <= x and b <= y and c <= z:
             if a == x: found_x = True
             if b == y: found_y = True
             if c == z: found_z = True

     return found_x and found_y and found_z

print(mergeTriplets([[2,5,3],[1,8,4],[1,7,5]], [2,7,5])) # True
print(mergeTriplets([[3,4,5],[4,5,6]], [3,2,5]))         # False
