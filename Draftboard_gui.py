import tkinter as tk
from Draftboard import Draftboard
from Prospect import Prospect
from selection_sort import *

class DraftboardGUI:
    def __init__(self, root, board):
        self.board = board
        self.view = []
        self.sort_function = by_rank

        root.title("Draft Day Board")

        self.header = tk.Label(root, font=("Arial", 14, "bold"))
        self.header.pack(pady=5)

        sort_row = tk.Frame(root)
        sort_row.pack(pady=2)
        tk.Label(sort_row, text="Sort by:").pack(side="left")
        for text, function in [("Rank", by_rank), ("Name", by_name), ("Position", by_position), ("40 time", by_forty_time)]:
            tk.Button(sort_row, text=text, command=lambda f=function: self.set_sort(f)).pack(side="left", padx=2)

        self.listbox = tk.Listbox(root, width=70, height=12)
        self.listbox.pack(padx=10)

        tk.Button(root, text="Draft selected player", command=self.draft).pack(pady=2)
        tk.Button(root, text="Undo last pick", command=self.undo).pack(pady=2)

        self.name = tk.Entry(root)
        self.position = tk.Entry(root)
        self.school = tk.Entry(root)
        self.forty = tk.Entry(root)
        self.score = tk.Entry(root)
        for label, entry in [("Name", self.name), ("Position", self.position),
                             ("School", self.school), ("40 time", self.forty),
                             ("Score (0-100)", self.score)]:
            tk.Label(root, text=label).pack()
            entry.pack()
        tk.Button(root, text="Add to board", command=self.add).pack(pady=5)

        tk.Label(root, text="Recent picks:").pack()
        picks_row = tk.Frame(root)
        picks_row.pack(padx=10)
        self.recent = tk.Listbox(picks_row, width=70, height=6)
        self.recent.pack(side="left")
        picks_scroll = tk.Scrollbar(picks_row, command=self.recent.yview)
        picks_scroll.pack(side="left", fill="y")
        self.recent.config(yscrollcommand=picks_scroll.set)
        self.status = tk.Label(root, fg="red")
        self.status.pack()

        self.refresh()

    def set_sort(self, sort_function):
        self.sort_function = sort_function
        self.refresh()

    def draft(self):
        selected = self.listbox.curselection()
        if not selected:
            self.status.config(text="Select a prospect first")
            return
        pick = self.board.make_pick(self.view[selected[0]])
        if pick is None:
            self.status.config(text="The draft is over")
        else:
            self.status.config(text="")
        self.refresh()

    def undo(self):
        if self.board.undo_pick() is None:
            self.status.config(text="No picks to undo")
        else:
            self.status.config(text="")
        self.refresh()

    def add(self):
        name = self.name.get().strip()
        if name == "":
            self.status.config(text="Name is required")
            return
        try:
            forty = float(self.forty.get())
            score = float(self.score.get())
        except ValueError:
            self.status.config(text="40 time and score must be numbers")
            return
        if not 0 <= score <= 100:
            self.status.config(text="Score must be from 0 to 100")
            return

        self.board.add_prospect(Prospect(name, self.position.get().strip(), self.school.get().strip(), forty, score))
        for box in (self.name, self.position, self.school, self.forty, self.score):
            box.delete(0, "end")
        self.status.config(text="")
        self.refresh()

        self.board.add_prospect(Prospect(name, self.position.get().strip().upper(), self.school.get().strip(), forty, score))
        for box in (self.name, self.position, self.school, self.forty, self.score):
            box.delete(0, "end")
        self.status.config(text="")
        self.refresh()

    def refresh(self):
        if self.board.current_pick > len(self.board.teams):
            self.header.config(text="Draft complete")
        else:
            team = self.board.teams[self.board.current_pick - 1]
            self.header.config(text=f"Pick #{self.board.current_pick} - {team}")

        self.view = self.board.sorted_ranked_prospects(self.sort_function)
        self.listbox.delete(0, "end")
        for i, p in enumerate(self.view):
            self.listbox.insert("end", f"{i + 1}. {p} | 40: {p.forty_time}")

        recent_picks = []
        for pick in self.board.pick_history.to_list():
            recent_picks.append(f"#{pick.pick_number} {pick.team} - {pick.prospect} | 40: {pick.prospect.forty_time}")
        self.recent.delete(0, "end")
        for pick_text in reversed(recent_picks):
            self.recent.insert("end", pick_text)
        self.recent.see("end") 


if __name__ == "__main__":
    teams = [
        "Titans", "Chargers", "Dolphins", "Jets", "Jets", "Cardinals", "Buccaneers", "Saints",
        "Falcons", "Ravens", "Raiders", "Eagles", "Texans", "Jets", "Commanders", "Patriots",
        "Cowboys", "Seahawks", "Panthers", "Browns", "Steelers", "Browns", "Giants", "Bengals",
        "Eagles", "Vikings", "Chiefs", "Lions", "Broncos", "Titans", "49ers", "Bills",
    ]
    board = Draftboard(teams)

    players = [
        ("Jeremiah Smith", "WR", "Ohio State", 4.32, 95.0),
        ("Colin Simmons", "LB/ED", "Texas", 4.58, 91.3),
        ("Dylan Stewart", "LB/ED", "South Carolina", 4.60, 91.1),
        ("Leonard Moore", "CB", "Notre Dame", 4.45, 89.5),
        ("Drew Mestemaker", "QB", "Oklahoma State", 4.75, 89.2),
        ("Darian Mensah", "QB", "Miami", 4.75, 89.1),
        ("Cam Coleman", "WR", "Texas", 4.42, 89.0),
        ("Arch Manning", "QB", "Texas", 4.62, 89.0),
        ("CJ Carr", "QB", "Notre Dame", 4.70, 88.7),
        ("Will Echoles", "DT", "Ole Miss", 5.10, 88.6),
        ("Ellis Robinson IV", "CB", "Georgia", 4.48, 88.5),
        ("Cayden Green", "OT", "Missouri", 5.20, 88.4),
        ("KJ Bolden", "S", "Georgia", 4.33, 87.8),
        ("Jordan Seaton", "OT", "LSU", 5.00, 87.2),
        ("Chris Cole", "LB", "Georgia", 4.55, 87.2),
        ("Kyngstonn Viliamu-Asa", "LB", "Notre Dame", 4.65, 87.2),
        ("Charlie Becker", "WR", "Indiana", 4.48, 87.1),
        ("Trevor Goosby", "OT", "Texas", 4.80, 87.1),
        ("Dante Moore", "QB", "Oregon", 4.90, 87.1),
        ("Trey'Dez Green", "TE", "LSU", 4.65, 87.1),
        ("Yhonzae Pierre", "LB/ED", "Alabama", 4.60, 87.1),
        ("Carter Smith", "OT", "Indiana", 5.18, 87.0),
        ("David Stone", "DT", "Oklahoma", 4.90, 86.9),
        ("Trevor Lauck", "OT", "Iowa", 5.30, 86.8),
        ("Kelley Jones", "CB", "Mississippi State", 4.42, 86.7),
        ("Ashton Hampton", "CB", "Clemson", 4.43, 86.4),
        ("KJ Duff", "WR", "Rutgers", 4.58, 86.4),
        ("Jadan Baugh", "RB", "Florida", 4.46, 86.3),
        ("Trinidad Chambliss", "QB", "Ole Miss", 4.45, 86.3),
        ("Tae Johnson", "S", "Notre Dame", 4.50, 86.3),
        ("A'Mauri Washington", "DT", "Oregon", 4.85, 86.3),
        ("Jayden Maiava", "QB", "USC", 4.75, 86.3),
        ("Justin Scott", "DT", "Miami", 4.90, 86.2),
        ("Julian Sayin", "QB", "Ohio State", 4.70, 86.1),
        ("Ahmad Hardy", "RB", "Missouri", 4.59, 86.0),
        ("Jamari Johnson", "TE", "Oregon", 4.74, 85.9),
        ("Nick Marsh", "WR", "Indiana", 4.38, 85.9),
        ("Matayo Uiagalelei", "DE/ED", "Oregon", 4.85, 85.9),
        ("Austin Siereveld", "OT", "Ohio State", 5.20, 85.9),
        ("Kade Pieper", "OG", "Iowa", 5.20, 85.8),
        ("A.J. Holmes Jr.", "DL", "Texas Tech", 4.95, 85.8),
        ("Austin Simmons", "QB", "Missouri", 4.65, 85.8),
        ("Greg Johnson", "C", "Minnesota", 5.25, 85.7),
        ("Will Heldt", "DE/ED", "Clemson", 4.80, 85.6),
        ("Damon Wilson II", "LB/ED", "Miami", 4.58, 85.5),
        ("John Henry Daley", "DE/ED", "Michigan", 4.78, 85.5),
        ("Zabien Brown", "CB", "Alabama", 4.34, 85.4),
        ("Clev Lubin", "LB/ED", "Louisville", 4.65, 85.4),
        ("Jacarrius Peak", "OT", "South Carolina", 5.10, 86.4),
        ("Boubacar Traore", "DL/ED", "Notre Dame", 4.68, 86.4),
    ]

    for name, position, school, forty_time, score in players:
        board.add_prospect(Prospect(name, position, school, forty_time, score))

    root = tk.Tk()
    DraftboardGUI(root, board)
    root.mainloop()