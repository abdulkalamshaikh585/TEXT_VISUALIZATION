import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

VOWELS = set("aeiouAEIOU")

def classify_text(s: str):
    vowels, consonants, numbers, symbols = [], [], [], []
    for ch in s:
        if ch.isspace():
            continue
        elif ch.isdigit():
            numbers.append(ch)
        elif ch.isalpha():
            (vowels if ch in VOWELS else consonants).append(ch)
        else:
            symbols.append(ch)
    return vowels, consonants, numbers, symbols

def update_stats(*_):
    s = input_text.get("1.0", "end-1c")
    vowels, consonants, numbers, symbols = classify_text(s)

    total_chars = sum(len(x) for x in (vowels, consonants, numbers, symbols))
    total_lbl_var.set(f"Total: {total_chars}")
    vowel_cnt_var.set(f"Vowels: {len(vowels)}")
    cons_cnt_var.set(f"Consonants: {len(consonants)}")
    num_cnt_var.set(f"Numbers: {len(numbers)}")
    sym_cnt_var.set(f"Symbols: {len(symbols)}")

    vowel_var.set(" ".join(vowels))
    cons_var.set(" ".join(consonants))
    num_var.set(" ".join(numbers))
    sym_var.set(" ".join(symbols))

    return len(vowels), len(consonants), len(numbers), len(symbols)

def show_visualization():
    vowels, cons, nums, syms = update_stats()
    counts = [vowels, cons, nums, syms]
    labels = ["Vowels", "Consonants", "Numbers", "Symbols"]
    colors = ["#FF4B5C", "#1ABC9C", "#F1C40F", "#9B59B6"]

    for widget in chart_frame.winfo_children():
        widget.destroy()

    fig, ax = plt.subplots(figsize=(5,3), dpi=100)
    ax.bar(labels, counts, color=colors, edgecolor="white", linewidth=1.5)
    ax.set_title("✨ Text Analysis Visualization ✨",
                 fontsize=14, fontweight="bold", color="#FFD700")
    ax.set_ylabel("Count")
    ax.set_facecolor("#2C2F33")
    ax.grid(axis="y", linestyle="--", alpha=0.7, color="gray")

    canvas = FigureCanvasTkAgg(fig, master=chart_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=5, pady=5)

def copy_to_clipboard(text_getter, label):
    text = text_getter()
    root.clipboard_clear()
    root.clipboard_append(text)
    messagebox.showinfo("Copied", f"Copied {label} to clipboard!")

def clear_all():
    input_text.delete("1.0", "end")
    update_stats()
    for widget in chart_frame.winfo_children():
        widget.destroy()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("🔥 Neon Text Analyzer 🔥")
root.geometry("1000x700")
root.configure(bg="#0f0c29")

style = ttk.Style(root)
style.theme_use("clam")
style.configure("TLabel", font=("Segoe UI", 11),
                background="#0f0c29", foreground="white")
style.configure("Header.TLabel", font=("Segoe UI Bold", 15),
                background="#0f0c29", foreground="#FF4B5C")
style.configure("Counter.TLabel", font=("Segoe UI", 11, "bold"),
                background="#0f0c29", foreground="#1ABC9C")
style.configure("TButton", font=("Segoe UI", 10, "bold"),
                padding=8, background="#FF4B5C", foreground="white")
style.map("TButton",
          background=[("!active", "#FF4B5C"), ("active", "#E74C3C")],
          foreground=[("!active", "white"), ("active", "yellow")])
style.configure("Card.TLabelframe", background="#302b63",
                foreground="white", borderwidth=2, relief="groove")
style.configure("Card.TLabelframe.Label",
                font=("Segoe UI Semibold", 12),
                background="#302b63", foreground="#FFD700")

ttk.Label(root, text="Enter text below and analyze:",
          style="Header.TLabel").pack(pady=(10, 4))

input_frame = ttk.Frame(root, style="Card.TLabelframe")
input_frame.pack(fill="x", padx=12, pady=5)

input_text = tk.Text(input_frame, height=6, wrap="word",
                     font=("Consolas", 12),
                     bg="#24243e", fg="white", insertbackground="white")
input_text.pack(side="left", fill="both", expand=True, padx=(0, 8), pady=4)

btns_col = ttk.Frame(input_frame, style="Card.TLabelframe")
btns_col.pack(side="left", fill="y", padx=4)
ttk.Button(btns_col, text="Analyze", command=update_stats).pack(fill="x", pady=(4, 2))
ttk.Button(btns_col, text="Visualization", command=show_visualization).pack(fill="x", pady=2)
ttk.Button(btns_col, text="Clear", command=clear_all).pack(fill="x", pady=2)

counters = ttk.Frame(root)
counters.pack(fill="x", padx=12, pady=(6, 2))

total_lbl_var = tk.StringVar(value="Total: 0")
vowel_cnt_var = tk.StringVar(value="Vowels: 0")
cons_cnt_var = tk.StringVar(value="Consonants: 0")
num_cnt_var = tk.StringVar(value="Numbers: 0")
sym_cnt_var = tk.StringVar(value="Symbols: 0")

for var in (total_lbl_var, vowel_cnt_var, cons_cnt_var, num_cnt_var, sym_cnt_var):
    ttk.Label(counters, textvariable=var, style="Counter.TLabel").pack(side="left", padx=8)

grid = ttk.Frame(root, style="Card.TLabelframe")
grid.pack(fill="both", expand=False, padx=12, pady=10)

def make_card(parent, title, var_getter, var_ref):
    card = ttk.Labelframe(parent, text=title, style="Card.TLabelframe")
    card.pack(side="left", fill="both", expand=True, padx=6)
    entry = ttk.Entry(card, textvariable=var_ref, font=("Consolas", 11),
                      background="#24243e", foreground="white")
    entry.pack(fill="x", padx=4, pady=(4, 6))
    ttk.Button(card, text="Copy",
               command=lambda: copy_to_clipboard(var_getter, title)).pack(padx=4, pady=(0, 6))
    return card

vowel_var, cons_var, num_var, sym_var = tk.StringVar(), tk.StringVar(), tk.StringVar(), tk.StringVar()
make_card(grid, "🅰️ Vowels", lambda: vowel_var.get(), vowel_var)
make_card(grid, "🅱️ Consonants", lambda: cons_var.get(), cons_var)
make_card(grid, "🔢 Numbers", lambda: num_var.get(), num_var)
make_card(grid, "🔣 Symbols", lambda: sym_var.get(), sym_var)

chart_frame = ttk.Frame(root, style="Card.TLabelframe")
chart_frame.pack(fill="both", expand=True, padx=12, pady=10)

input_text.bind("<KeyRelease>", update_stats)
update_stats()
root.mainloop()
