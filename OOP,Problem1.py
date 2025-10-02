class MatingGame:
    def __init__(self, name1, name2):

        self.name1 = name1.lower().replace(" ", "")
        self.name2 = name2.lower().replace(" ", "")

    def _remove_common_letters(self):
        # Convert to lists for easier removal
        name1_list = list(self.name1)
        name2_list = list(self.name2)

        for ch in self.name1:
            if ch in name2_list:
                name1_list.remove(ch)
                name2_list.remove(ch)


        return len(name1_list) + len(name2_list)

    def play(self):
        count = self._remove_common_letters()


        if count == 0:
            return "Not compatible! Single forever </3"

        flames = ["Friendship", "Love", "Affection", "Marriage", "Enemy", "Sibling"]

        # Circular elimination
        idx = 0
        while len(flames) > 1:
            idx = (idx + count - 1) % len(flames)
            flames.pop(idx)

        return flames[0]


if __name__ == "__main__":
    print(" Welcome to the Mating Game (FLAMES) ")
    name1 = input("Enter your name: ")
    name2 = input("Enter partner's name: ")

    game = MatingGame(name1, name2)
    print("Result:", game.play())

