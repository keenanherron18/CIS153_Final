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

    def remove_prospect(self, prospect):
        heap = self.prospect_board
        index = -1
        for i in range(heap.get_length()):
            if heap.heap_list[i] is prospect:
                index = i
                break

        if index == -1:
            return None

        last = heap.heap_list.pop()
        if index == heap.get_length():
            return prospect

        heap.heap_list[index] = last
        heap.percolate_up(index)
        heap.percolate_down(index)
        return prospect

    def best_available(self):
        return self.prospect_board.peek()

    def make_pick(self, prospect):
        if self.current_pick > len(self.teams):
            return None

        removed = self.remove_prospect(prospect)
        if removed is None:
            return None

        team = self.teams[self.current_pick - 1]
        pick = Pick(self.current_pick, team, removed)
        self.current_pick = self.current_pick + 1
        return pick

    def undo_pick(self):
        pass
