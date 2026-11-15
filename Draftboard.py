from Maxheap import Maxheap
from Pick import Pick
from Prospect import Prospect
class Draftboard:
    def __init__(self, teams):
        self.prospect_board = Maxheap() 
        self.pick_history = None
        self.current_pick = 1
        self.teams = teams

    def add_prospect(self, prospect):
        self.prospect_board.insert(prospect)

    def best_available(self):
        return self.prospect_board.peek()

    def make_pick(self):
        if self.prospect_board.get_length() == 0:
            return None

        if self.current_pick > len(self.teams):
            return None

        prospect = self.prospect_board.remove()
        team = self.teams[self.current_pick - 1]
        pick = Pick(self.current_pick, team, prospect)

        self.current_pick = self.current_pick + 1
        return pick

    def undo_pick(self):
        pass
