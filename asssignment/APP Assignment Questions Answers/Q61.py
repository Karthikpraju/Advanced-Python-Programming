# Question 61: Precious Metal Loan Management
# Question
# A financial institution provides loans against Gold, Silver, and Platinum ornaments. The interest rate is
# determined based on the type of metal and its purity (Gold: 18K, 22K, 24K; Silver: 925, 950, 999;
# Platinum: 900, 950, 999). Write a Python program defining calculate_interest(metal,
# purity, amount, tenure) that handles missing function arguments using TypeError, invalid
# metal types or unsupported purity values using ValueError, and uses try, except, else, and
# finally blocks appropriately.

def calculate_interest(metal, purity, amount, tenure):
    rates = {
        "gold": {18: 10.5, "18K": 10.5, 22: 9.5, "22K": 9.5, 24: 8.5,
"24K": 8.5},
        "silver": {925: 12.0, 950: 11.5, 999: 11.0},
        "platinum": {900: 10.0, 950: 9.5, 999: 9.0}
    }
    metal_key = str(metal).strip().lower()
    if metal_key not in rates:
        raise ValueError(f"Invalid metal type: {metal}")
    purity_key = purity.strip().upper() if isinstance(purity, str) else
purity
    if purity_key not in rates[metal_key]:
        raise ValueError(f"Unsupported purity {purity} for {metal}")
    rate = rates[metal_key][purity_key]
    return rate, (amount * rate * tenure) / 100

def test_case(fn):
    try:
         rate, interest = fn()
    except TypeError as te:
         print("TypeError:", te)
    except ValueError as ve:
         print("ValueError:", ve)
    else:
         print(f"Rate: {rate}%, Interest: {interest:.2f}")
    finally:






           print("Loan check finished.\n")

test_case(lambda: calculate_interest())
test_case(lambda: calculate_interest("gold"))
test_case(lambda: calculate_interest("diamond", 999, 100000, 2))
test_case(lambda: calculate_interest("gold", 22, 500000, 2))
