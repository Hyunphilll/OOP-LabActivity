import random

class LotteryGame:
    def __init__(self):
        self.winning_numbers = set(random.sample(range(1, 61), 6))

    def check_ticket(self, player_numbers):
        matches = self.winning_numbers.intersection(set(player_numbers))
        count_matches = len(matches)

        if count_matches == 6:
            prize = 1_000_000
        else:
            prize = count_matches * 1000

        return {
            "Winning Numbers": sorted(self.winning_numbers),
            "Player Numbers": sorted(player_numbers),
            "Matches": sorted(matches),
            "Match Count": count_matches,
            "Prize": f"₱{prize:,}"
        }


if __name__ == "__main__":
    print("Welcome to the Lottery Game (6/60)!")
    player_numbers = set()

    while len(player_numbers) < 6:
        try:
            num = int(input(f"Enter number {len(player_numbers)+1}/6 (1-60): "))
            if 1 <= num <= 60:
                if num not in player_numbers:
                    player_numbers.add(num)
                else:
                    print("Duplicate number! Try again.")
            else:
                print("Number must be between 1 and 60.")
        except ValueError:
            print("Please enter a valid number.")

    lottery = LotteryGame()
    result = lottery.check_ticket(player_numbers)

    print("\n--- Lottery Results ---")
    for key, val in result.items():
        print(f"{key}: {val}")
