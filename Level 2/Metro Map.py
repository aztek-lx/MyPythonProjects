import tkinter as tk
def draw_station_dot(canvas, x, y, color, is_hub=False):
    r = 6
    canvas.create_oval(x - r - 2, y - r - 2, x + r + 2, y + r + 2, fill='white', outline=color, width=2)
    canvas.create_oval(x - r + 2, y - r + 2, x + r - 2, y + r - 2, fill=color, outline=color)
    if is_hub:
        canvas.create_oval(x - r - 6, y - r - 6, x + r + 6, y + r + 6, outline='black', width=2)


def draw_corridor(canvas, stations, origin, step, color, label_shift, hub):
    x, y = origin
    dx, dy = step
    lx, ly = label_shift

    for i, name in enumerate(stations):
        if i + 1 < len(stations):
            canvas.create_line(x, y, x + dx, y + dy, fill=color, width=4)
        draw_station_dot(canvas, x, y, color, is_hub=(name == hub))
        canvas.create_text(x + lx, y + ly, text=name, fill=color, font=('Helvetica', 8, 'bold'))
        x += dx
        y += dy
def stops_between(line, a, b):
    return abs(line.index(a) - line.index(b))


def fare_calculation():
    start = from_var.get()
    end = to_var.get()

    if not start or not end:
        result_label.configure(text='FARE = Select both stations')
        return

    start_line = purple_line if start in purple_line else green_line
    end_line = purple_line if end in purple_line else green_line

    if start_line is end_line:
        stops = stops_between(start_line, start, end)
    else:
        stops = stops_between(start_line, start, hub_station) + stops_between(end_line, hub_station, end)

    result_label.configure(text='FARE = INR ' + str(stops * 20))


purple_line = [
    'Indiranagar', 'Halasuru', 'Trinity', 'MG Road', 'Majestic', 'Magadi Road', 'Mysuru Road',
]

green_line = [
    'Yeshwanthpur', 'Srirampura', 'Majestic', 'Chickpete', 'Lalbagh', 'Jayanagar', 'RV Road',
]

hub_station = 'Majestic'

root = tk.Tk()
root.title('Namma Metro - Purple Line Fare Calculator')
root.configure(bg='Lavender')
root.geometry('640x620+20+20')

board = tk.Canvas(
    root,
    width=580,
    height=460,
    bg='WhiteSmoke',
    highlightthickness=1,
    highlightbackground='SlateGray',
)
board.pack(pady=10)
draw_corridor(board, purple_line, (55, 220), (82, 0), 'Purple', (0, 28), hub_station)
draw_corridor(board, green_line, (383, 45), (0, 62), 'SeaGreen', (55, 0), hub_station)

selectable_stations = [s for s in purple_line + green_line if s != hub_station]

board.create_text(95, 375, text='From', fill='DimGray', font=('Helvetica', 9, 'bold'))
from_var = tk.StringVar()
tk.OptionMenu(root, from_var, *selectable_stations).place(x=55, y=405)

board.create_text(335, 375, text='To', fill='DimGray', font=('Helvetica', 9, 'bold'))
to_var = tk.StringVar()
tk.OptionMenu(root, to_var, *selectable_stations).place(x=295, y=405)
tk.Button(
    root,
    text='Calculate Fare',
    command=fare_calculation,
    bg='Purple',
    fg='white',
    font=('Helvetica', 10, 'bold'),
).pack(pady=6)

result_label = tk.Label(root, text='FARE = INR 0', bg='Lavender', fg='black', font=('Helvetica', 12, 'bold'))
result_label.pack(pady=4)

root.mainloop()
