from Draftboard import  Draftboard
from Prospect import Prospect

board = Draftboard(["Broncos", "Chiefs", "Raiders"])

# All prospect information is from nfldraftbuzz.com
board.add_prospect(Prospect("Jeremiah Smith", "WR", "Ohio State", 4.32, 95.0))
board.add_prospect(Prospect("Colin Simmons", "LB", "Texas", 4.58, 91.3))
board.add_prospect(Prospect("Dylan Stewart", "LB", "South Carolina", 4.60, 91.1))
board.add_prospect(Prospect("Darian Mensah", "QB", "Miami", 4.75, 89.7))

print("Best available: ", board.best_available())

for _ in range(4):
    pick = board.make_pick()
    if pick is None or pick.prospect is None:
        print("No pick made")
    else:
        print(pick.pick_number, pick.team, pick.prospect.name, pick.prospect.score)

print("Left on board: ", board.best_available())