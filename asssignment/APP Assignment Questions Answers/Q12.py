# Question 12: Coin Change
# Question
# You are given an integer array coins representing coins of different denominations and an integer
# amount representing a total amount of money. Return the fewest number of coins that you need to
# make up that amount. If that amount of money cannot be made up by any combination of the coins,
# return -1. You may assume that you have an infinite number of each kind of coin.
# Constraints: 1 <= coins.length <= 12, 1 <= coins[i] <= 2³¹ - 1, 0 <= amount <=
# 10⁴
# Example 1: coins = [1,2,5], amount = 11 → 3 (11 = 5 + 5 + 1)
# Example 2: coins = [2], amount = 3 → -1
# Example 3: coins = [1], amount = 0 → 0

def coinChange(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

     for a in range(1, amount + 1):
         for coin in coins:
             if coin <= a:
                 dp[a] = min(dp[a], 1 + dp[a - coin])

     return dp[amount] if dp[amount] <= amount else -1

print(coinChange([1, 2, 5], 11)) # 3
print(coinChange([2], 3))        # -1
