import unittest
from Draftboard import Draftboard
from LinkedStack import LinkedStack
from Maxheap import Maxheap
from Prospect import Prospect
from selection_sort import *

def make_players():
    return [
        Prospect("Bob", "WR", "Iowa", 4.40, 80.0),
        Prospect("Jim", "QB", "Iowa State", 8.23, 1.0),
        Prospect("Gregory", "LB", "Kennesaw State", 3.99, 100.0)
    ]

def names(players):
    return [p.name for p in players]

class TestDraftboardProgram(unittest.TestCase):
    def test_empty_heap(self):
        heap = Maxheap()
        self.assertIsNone(heap.peek())
        self.assertIsNone(heap.remove())

    def test_removes_highest_score_first(self):
        heap = Maxheap()
        for player in make_players():
            heap.insert(player)
        self.assertEqual(names([heap.remove(), heap.remove(), heap.remove()]), ["Gregory", "Bob", "Jim"])

    def test_empty_stack(self):
        stack = LinkedStack()
        self.assertTrue(stack.is_empty())
        self.assertIsNone(stack.pop())

    def test_lifo(self):
        stack = LinkedStack()
        stack.push("first")
        stack.push("second")
        self.assertEqual(stack.pop(), "second")
        self.assertEqual(stack.pop(), "first")

    def setUp(self):
        self.board = Draftboard(["Broncos", "Chiefs"])
        self.players = make_players()
        for player in self.players:
            self.board.add_prospect(player)

    def test_make_pick(self):
        carl = self.players[0]
        pick = self.board.make_pick(carl)
        assert pick is not None
        self.assertEqual(pick.team, "Broncos")
        self.assertIs(pick.prospect, carl)
        self.assertNotIn(carl, self.board.sorted_ranked_prospects())

    def test_undo_pick(self):
        self.board.make_pick(self.players[0])
        self.board.undo_pick()
        self.assertEqual(self.board.current_pick, 1)
        self.assertIn(self.players[0], self.board.sorted_ranked_prospects())

    def test_undo_no_picks(self):
        self.assertIsNone(self.board.undo_pick())

    def test_no_picks_after_draft(self):
        self.board.make_pick(self.players[0])
        self.board.make_pick(self.players[1])
        self.assertIsNone(self.board.make_pick(self.players[2]))

    def test_by_rank(self):
        self.assertEqual(names(by_rank(make_players())), ["Gregory", "Bob", "Jim"])

    def test_by_position(self):
        self.assertEqual(names(by_position(make_players())), ["Gregory", "Jim", "Bob"])

    def test_by_name(self):
        self.assertEqual(names(by_name(make_players())), ["Bob", "Gregory", "Jim"])

    def test_by_forty_time(self):
        self.assertEqual(names(by_forty_time(make_players())), ["Gregory", "Bob", "Jim"])

if __name__ == "__main__":
    unittest.main()