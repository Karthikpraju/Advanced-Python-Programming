# Question 31: Card Drawing Probabilities
# Question
# You are given a list of drawn cards from a standard 52-card deck. Each card is represented as a string
# (e.g., "AH", "10D", "KS").
#
#
#
#
#
#
#
# Your task is to:
#   1. Calculate the probability of drawing each category: Ace, Face card (J, Q, K), Red card (Hearts,
#      Diamonds)
#   2. Identify the most frequent category among the above
#   3. Compute the probability of drawing a black card
# Constraints: 1 ≤ N ≤ 10⁵ , valid cards from standard deck, cards may repeat.
# Input: cards = ["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"]
# Output: P(Ace)=0.125 P(Face)=0.50 P(Red)=0.50, Most Frequent Category: Face,
# P(Black)=0.50

def analyze_cards(cards):
    n = len(cards)
    ace = sum(1 for c in cards if c[:-1] == 'A')
    face = sum(1 for c in cards if c[:-1] in {'J', 'Q', 'K'})
    red = sum(1 for c in cards if c[-1] in {'H', 'D'})
    black = sum(1 for c in cards if c[-1] in {'C', 'S'})

      counts = {"Ace": ace, "Face": face, "Red": red}
      most_freq = max(counts, key=counts.get)

      print(f"P(Ace)={ace/n:.3f} P(Face)={face/n:.2f} P(Red)={red/n:.2f}")
      print(f"Most Frequent Category: {most_freq}")
      print(f"P(Black)={black/n:.2f}")

analyze_cards(["AH", "10D", "KC", "QS", "2H", "JD", "7C", "KH"])
