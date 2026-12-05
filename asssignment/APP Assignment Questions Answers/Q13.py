# Question 13: Cheapest Flights Within K Stops
# Question
# There are n cities connected by some number of flights. You are given an array flights where
# flights[i] = [fromᵢ, toᵢ, priceᵢ] indicates that there is a flight from city fromᵢ to city
# toᵢ with cost priceᵢ. You are also given three integers src, dst, and k, return the cheapest price
# from src to dst with at most k stops. If there is no such route, return -1.
#
#
#
#
#
#
#
# Constraints: 2 <= n <= 100, 0 <= flights.length <= n*(n-1)/2, 1 <= priceᵢ <= 10⁴ ,
# 0 <= src, dst, k < n, src != dst
# Example 1: n = 4, flights =
# [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k =
# 1 → 700
# Example 2: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst =
# 2, k = 1 → 200
# Example 3: n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst =
# 2, k = 0 → 500

def findCheapestPrice(n, flights, src, dst, k):
    prices = [float("inf")] * n
    prices[src] = 0

     for _ in range(k + 1):
         temp = prices.copy()
         for u, v, price in flights:
             if prices[u] != float("inf") and prices[u] + price < temp[v]:
                 temp[v] = prices[u] + price
         prices = temp

     return -1 if prices[dst] == float("inf") else prices[dst]

print(findCheapestPrice(4,
[[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1)) # 700
