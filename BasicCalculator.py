import tkinter as tk
from tkinter import messagebox

# Stack for DSA
calculation_history = []

# Colors
BG_COLOR = "#222831"
DISPLAY_COLOR = "#393E46"
OUTPUT_COLOR = "#1B262C"
BTN_COLOR = "#00ADB5"
BTN_HOVER = "#08D9D6"
TEXT_COLOR = "white"


# Functions
def evaluate_expression(event=None):
    try:
        expression = entry.get()
        result = str(eval(expression))
        calculation_history.append((expression, result))
        output_label.config(text=result)  # Show result separately
    except Exception:
        messagebox.showerror("Error", "Invalid Expression")


def clear_all():
    entry.delete(0, tk.END)
    output_label.config(text="")


def delete_last_char():
    pos = entry.index(tk.INSERT)
    if pos > 0:
        entry.delete(pos - 1)


def undo_last():
    if calculation_history:
        calculation_history.pop()
        if calculation_history:
            last_expr, last_result = calculation_history[-1]
            entry.delete(0, tk.END)
            entry.insert(tk.END, last_expr)
            output_label.config(text=last_result)
        else:
            entry.delete(0, tk.END)
            output_label.config(text="")
    else:
        messagebox.showinfo("Undo", "No history to undo!")


def show_history():
    if calculation_history:
        history_text = "\n".join(
            [f"{expr} = {res}" for expr, res in calculation_history[::-1]]
        )
        messagebox.showinfo("History", history_text)
    else:
        messagebox.showinfo("History", "No history available.")


def move_cursor_left():
    pos = entry.index(tk.INSERT)
    if pos > 0:
        entry.icursor(pos - 1)


def move_cursor_right():
    pos = entry.index(tk.INSERT)
    if pos < len(entry.get()):
        entry.icursor(pos + 1)


# Hover effect for buttons
def on_enter(e):
    e.widget.config(bg=BTN_HOVER)


def on_leave(e):
    e.widget.config(bg=BTN_COLOR)


# Main Window
root = tk.Tk()
root.title("Python Calculator with DSA")
root.geometry("350x600")
root.config(bg=BG_COLOR)
root.resizable(False, False)

# Input Display
entry = tk.Entry(
    root,
    font=("Consolas", 20),
    borderwidth=0,
    relief="flat",
    bg=DISPLAY_COLOR,
    fg=TEXT_COLOR,
    justify="right",
    insertbackground=TEXT_COLOR,
)
entry.pack(pady=(20, 5), padx=10, fill=tk.BOTH, ipady=15)

# Output Display
output_label = tk.Label(
    root,
    text="",
    font=("Consolas", 18, "bold"),
    bg=OUTPUT_COLOR,
    fg="#FFD369",
    anchor="e",
    padx=10,
)
output_label.pack(padx=10, pady=(0, 20), fill=tk.BOTH, ipady=15)

# Bind Enter Key
entry.bind("<Return>", evaluate_expression)

# Button Frame
button_frame = tk.Frame(root, bg=BG_COLOR)
button_frame.pack()

buttons = [
    "7",
    "8",
    "9",
    "/",
    "4",
    "5",
    "6",
    "*",
    "1",
    "2",
    "3",
    "-",
    "0",
    ".",
    "=",
    "+",
]

row, col = 0, 0
for btn in buttons:

    def cmd(x=btn):
        if x == "=":
            evaluate_expression()
        else:
            entry.insert(tk.INSERT, x)

    b = tk.Button(
        button_frame,
        text=btn,
        font=("Arial", 16, "bold"),
        bg=BTN_COLOR,
        fg=TEXT_COLOR,
        width=5,
        height=2,
        activebackground=BTN_HOVER,
        relief="flat",
        command=cmd,
    )
    b.grid(row=row, column=col, padx=3, pady=3)
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Extra Buttons
extra_frame = tk.Frame(root, bg=BG_COLOR)
extra_frame.pack(pady=10)

for txt, cmd in [
    ("Clear", clear_all),
    ("Back", delete_last_char),
    ("Undo", undo_last),
    ("History", show_history),
    ("◀", move_cursor_left),
    ("▶", move_cursor_right),
]:
    b = tk.Button(
        extra_frame,
        text=txt,
        font=("Arial", 12, "bold"),
        bg="#FF5722",
        fg=TEXT_COLOR,
        width=6,
        height=1,
        activebackground="#FF784E",
        relief="flat",
        command=cmd,
    )
    b.pack(side=tk.LEFT, padx=3, pady=3)
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)

root.mainloop()
