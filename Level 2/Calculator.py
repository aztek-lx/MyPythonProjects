import tkinter as tk

# --- App setup ---
app = tk.Tk()
app.title("Calc")
app.geometry("320x360")
app.resizable(False, False)
app.configure(bg="#1e1f24")

# --- Button handlers ---
def handle_digit(digit):
    current_value = input_display.cget("text")
    input_display.configure(text=current_value + str(digit))

def handle_operator(op):
    current_value = input_display.cget("text")
    saved_expr = history_display.cget("text")

    history_display.configure(text=saved_expr + current_value + op)
    input_display.configure(text="")

def clear_all():
    history_display.configure(text="")
    input_display.configure(text="")

def calculate_result():
    current_value = input_display.cget("text")
    saved_expr = history_display.cget("text")

    history_display.configure(text=saved_expr + current_value + " = ")

    try:
        answer = eval(saved_expr + current_value)
        input_display.configure(text=str(answer))
    except:
        input_display.configure(text="ERROR !!!")

# --- Displays ---
history_display = tk.Label(
    app,
    text="",
    bg="#2b2d36",
    fg="#a0a4b8",
    font=("Helvetica", 11),
    width=30,
    height=2,
    borderwidth=2,
    relief="flat",
    anchor=tk.E,
)
history_display.grid(row=0, column=0, columnspan=5, padx=6, pady=(8, 2), sticky=tk.NSEW)

input_display = tk.Label(
    app,
    text="",
    bg="#2b2d36",
    fg="#ffffff",
    font=("Helvetica", 18, "bold"),
    width=16,
    height=2,
    borderwidth=2,
    relief="flat",
    anchor=tk.E,
)
input_display.grid(row=1, column=0, columnspan=5, padx=6, pady=(0, 8), sticky=tk.NSEW)

# --- Keypad ---
num_bg = "#3a3d4a"
op_bg = "#4b5267"
clear_bg = "#8f3d46"
eq_bg = "#2f7a5f"
texxt = "#f4f5f7"

tk.Button(text="7", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(7)).grid(row=2, column=0, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="8", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(8)).grid(row=2, column=1, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="9", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(9)).grid(row=2, column=2, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="/", fg=texxt, bg=op_bg, font=("Helvetica", 12), command=lambda: handle_operator("/")).grid(row=2, column=3, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="C", fg=texxt, bg=clear_bg, font=("Helvetica", 12, "bold"), command=clear_all).grid(row=2, column=4, rowspan=2, padx=2, pady=2, sticky=tk.NSEW)

tk.Button(text="4", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(4)).grid(row=3, column=0, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="5", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(5)).grid(row=3, column=1, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="6", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(6)).grid(row=3, column=2, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="*", fg=texxt, bg=op_bg, font=("Helvetica", 12), command=lambda: handle_operator("*")).grid(row=3, column=3, padx=2, pady=2, sticky=tk.NSEW)

tk.Button(text="1", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(1)).grid(row=4, column=0, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="2", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(2)).grid(row=4, column=1, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="3", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(3)).grid(row=4, column=2, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="-", fg=texxt, bg=op_bg, font=("Helvetica", 12), command=lambda: handle_operator("-")).grid(row=4, column=3, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="=", fg=texxt, bg=eq_bg, font=("Helvetica", 12, "bold"), command=calculate_result).grid(row=4, column=4, rowspan=2, padx=2, pady=2, sticky=tk.NSEW)

tk.Button(text="0", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(0)).grid(row=5, column=0, columnspan=2, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text=".", fg=texxt, bg=num_bg, font=("Helvetica", 12), command=lambda: handle_digit(".")).grid(row=5, column=2, padx=2, pady=2, sticky=tk.NSEW)
tk.Button(text="+", fg=texxt, bg=op_bg, font=("Helvetica", 12), command=lambda: handle_operator("+")).grid(row=5, column=3, padx=2, pady=2, sticky=tk.NSEW)

app.mainloop()
