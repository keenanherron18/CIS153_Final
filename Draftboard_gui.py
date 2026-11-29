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

        self.recent = tk.Label(root, justify="left")
        self.recent.pack()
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

        text = "Recent picks:\n"
        for pick in self.board.pick_history.to_list()[:3]:
            text += f"#{pick.pick_number} {pick.team} - {pick.prospect.name}\n"
        self.recent.config(text=text)


if __name__ == "__main__":
    board = Draftboard(["Broncos", "Chiefs", "Raiders"])
    board.add_prospect(Prospect("Jeremiah Smith", "WR", "Ohio State", 4.32, 95.0))
    board.add_prospect(Prospect("Colin Simmons", "LB", "Texas", 4.58, 91.3))
    board.add_prospect(Prospect("Dylan Stewart", "LB", "South Carolina", 4.60, 91.1))
    board.add_prospect(Prospect("Darian Mensah", "QB", "Miami", 4.75, 89.7))

    root = tk.Tk()
    DraftboardGUI(root, board)
    root.mainloop()