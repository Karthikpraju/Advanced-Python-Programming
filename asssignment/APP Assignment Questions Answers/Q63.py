# Question 63: Debugging a Coin-Toss Game
# Question
# You are developing a Coin Toss Prediction Game for an online gaming application. The program asks the
# player to predict whether a randomly tossed coin will result in heads or tails. The application is giving
# unexpected results during testing. As a programmer, you need to use Python debugging techniques
# (breakpoint(), p guess, p type(guess), n, c, verifying result == guess, and observing
# random values) to examine the program execution and verify that the game logic is working correctly.

import random

def coin_toss_game():
    guess = input("Predict Heads or Tails: ").strip().lower()
    toss = random.randint(0, 1) # 0 -> heads, 1 -> tails
    result = "heads" if toss == 0 else "tails"

      # Uncomment breakpoint() during debugging to inspect variables:
      # breakpoint() # Use: p guess, p type(guess), p toss, p result, n, c

      if result == guess:
          print(f"You win! The coin landed on {result}.")
      else:
          print(f"You lose! The coin landed on {result}.")

coin_toss_game()
