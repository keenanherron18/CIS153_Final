from Draftboard import  Draftboard
from Prospect import Prospect

board = Draftboard(["Broncos", "Chiefs", "Raiders"])

# All prospect information is from nfldraftbuzz.com
smith = Prospect("Jeremiah Smith", "WR", "Ohio State", 4.32, 95.0)
simmons = Prospect("Colin Simmons", "LB", "Texas", 4.58, 91.3)
stewart = Prospect("Dylan Stewart", "LB", "South Carolina", 4.60, 91.1)
mensah = Prospect("Darian Mensah", "QB", "Miami", 4.75, 89.7)

board.add_prospect(smith)
board.add_prospect(simmons)
board.add_prospect(stewart)
board.add_prospect(mensah)

print("Best available: ", board.best_available())

picks = [board.make_pick(simmons), board.make_pick(stewart)]

for pick in picks:
	if pick is not None:
		print(pick.pick_number, pick.team, pick.prospect.name)

print("Best left on board: ", board.best_available())