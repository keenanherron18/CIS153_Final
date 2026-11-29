from Maxheap import Maxheap
from Pick import Pick
from Prospect import Prospect
from LinkedStack import LinkedStack
from selection_sort import by_rank
class Draftboard:
    def __init__(self, teams):
        self.prospect_board = Maxheap() 
        self.pick_history = LinkedStack()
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
        self.pick_history.push(pick)
        self.current_pick = self.current_pick + 1
        return pick

    def undo_pick(self):
        if self.pick_history.is_empty():
            return None
        pick = self.pick_history.pop()
        if pick is None:
            return None
        self.prospect_board.insert(pick.prospect)
        self.current_pick = self.current_pick - 1
        return pick

    def sorted_ranked_prospects(self, sort_function=by_rank):
        return sort_function(self.prospect_board.heap_list)
