import tkinter as tk
from tkinter import ttk
from models import Player, engine
from sqlalchemy.orm import sessionmaker

Session = sessionmaker(bind=engine)
session = Session()

def save_player():
    try:
        player = Player(
            name=entry_name.get(),
            games_played=int(entry_gp.get()),
            points=int(entry_pts.get()),
            rebounds=int(entry_reb.get()),
            assists=int(entry_ast.get()),
            steals=int(entry_stl.get()),
            blocks=int(entry_blk.get()),
            turnovers=int(entry_to.get()),
            fouls=int(entry_foul.get()),
            three_point_pct=float(entry_3p.get()),
            win_pct=float(entry_win.get())
        )
        session.add(player)
        session.commit()
        label_result.config(text=f"Saved stats for {player.name}")
        refresh_table()
    except ValueError:
        label_result.config(text="Please enter valid numbers.")

def refresh_table():
    for row in table.get_children():
        table.delete(row)
    players = session.query(Player).all()
    for i, p in enumerate(players):
        table.insert("", "end", values=(
            p.name, p.games_played, p.points, p.rebounds, p.assists,
            p.steals, p.blocks, p.turnovers, p.fouls,
            f"{p.three_point_pct:.2f}", f"{p.win_pct:.2f}"
        ), tags=('oddrow' if i % 2 else 'evenrow'))

root = tk.Tk()
root.title("🏀 2k26 Player Stats Tracker")
root.state('zoomed')

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview",
    background="#f4f4f4",
    foreground="black",
    rowheight=25,
    fieldbackground="#f4f4f4",
    font=("Helvetica", 10))
style.map("Treeview", background=[("selected", "#ffa500")])
style.configure("Treeview.Heading", font=("Helvetica", 11, "bold"), background="#ff6600", foreground="white")
style.configure("TButton", font=("Helvetica", 10, "bold"), background="#ff6600", foreground="white")

main_frame = tk.Frame(root, bg="#222")
main_frame.pack(fill=tk.BOTH, expand=1)

canvas = tk.Canvas(main_frame, bg="#222")
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=1)

scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

canvas.configure(yscrollcommand=scrollbar.set)

# Centered container with fixed width
container_frame = tk.Frame(canvas, bg="#222", width=1000, height=800)
form_window = canvas.create_window((0, 0), window=container_frame, anchor="center")

def center_container(event):
    canvas_width = event.width
    canvas_height = event.height
    canvas.coords(form_window, canvas_width // 2, canvas_height // 2)
    canvas.configure(scrollregion=canvas.bbox("all"))

canvas.bind("<Configure>", center_container)

# Actual form inside the container
form_frame = tk.Frame(container_frame, bg="#222")
form_frame.pack(fill=tk.BOTH, expand=True)

title = tk.Label(form_frame, text="🏀 2k26 Player Stats Tracker", font=("Helvetica", 20, "bold"), fg="white", bg="#222")
title.pack(pady=20)

def stat_row(label_text):
    row = tk.Frame(form_frame, bg="#222")
    row.pack(pady=5)
    label = tk.Label(row, text=label_text, font=("Helvetica", 12), fg="white", bg="#222", width=15, anchor="e")
    label.pack(side=tk.LEFT)
    entry = tk.Entry(row, font=("Helvetica", 12), width=20)
    entry.pack(side=tk.LEFT)
    return entry

entry_name = stat_row("Player Name")
entry_gp = stat_row("Games Played")
entry_pts = stat_row("Points")
entry_reb = stat_row("Rebounds")
entry_ast = stat_row("Assists")
entry_stl = stat_row("Steals")
entry_blk = stat_row("Blocks")
entry_to = stat_row("Turnovers")
entry_foul = stat_row("Fouls")
entry_3p = stat_row("3 Point %")
entry_win = stat_row("Win %")

btn_save = tk.Button(form_frame, text="Save Stats", command=save_player)
btn_save.pack(pady=10)

label_result = tk.Label(form_frame, text="", fg="#ffa500", bg="#222", font=("Helvetica", 12, "bold"))
label_result.pack()

table_frame = tk.Frame(form_frame, bg="#222")
table_frame.pack(pady=20, fill=tk.X)

table = ttk.Treeview(table_frame, columns=(
    "Name", "GP", "PTS", "REB", "AST", "STL", "BLK", "TO", "FOUL", "3P%", "WIN%"
), show="headings", height=15)

column_widths = {
    "Name": 150, "GP": 100, "PTS": 100, "REB": 100, "AST": 100,
    "STL": 100, "BLK": 100, "TO": 100, "FOUL": 100, "3P%": 100, "WIN%": 100
}

for col in table["columns"]:
    table.heading(col, text=col)
    table.column(col, width=column_widths[col], anchor="center")

table.tag_configure('oddrow', background="#ffffff")
table.tag_configure('evenrow', background="#e6e6e6")

table.pack(fill=tk.X)

refresh_table()
root.mainloop()