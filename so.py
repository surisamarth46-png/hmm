# propose_sharanya.py
# Python 3 (works on Windows / macOS / Linux with tkinter installed)
#
# A sweet interactive GUI to ask Sharanya to be your girlfriend.
# Customize the 'crush_name' variable below if needed.

import tkinter as tk
import random
import math
from tkinter import messagebox

crush_name = "Sharanya"   # <--- her name (already set by you)

# ---------- Main window ----------
root = tk.Tk()
root.title("A Question for " + crush_name)
root.geometry("520x420")
root.resizable(False, False)
root.configure(bg="#FFF7F9")

# Center the window on screen
root.update_idletasks()
w = 520
h = 420
ws = root.winfo_screenwidth()
hs = root.winfo_screenheight()
x = (ws // 2) - (w // 2)
y = (hs // 2) - (h // 2) - 30
root.geometry(f"{w}x{h}+{x}+{y}")

# ---------- Canvas for heart and confetti ----------
canvas = tk.Canvas(root, width=520, height=300, bg="#FFF7F9", highlightthickness=0)
canvas.pack(pady=(10, 0))

# ---------- Heart drawing (parametric heart) ----------
def heart_coords(cx, cy, scale=1.0, steps=200):
    pts = []
    for i in range(steps+1):
        t = math.pi * 2 * i / steps
        # Parametric heart curve
        x = 16 * math.sin(t)**3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        pts.append((cx + x * scale, cy - y * scale))
    return pts

heart_scale = 7.5
heart_center = (260, 150)
heart_pts = heart_coords(heart_center[0], heart_center[1], heart_scale)
heart_id = canvas.create_polygon(heart_pts, fill="#FF5C8A", outline="#D23B6E", width=2)

# ---------- Pulsing animation ----------
pulse_dir = 1
pulse_step = 0.12
pulse_min, pulse_max = 6.8, 8.0
current_scale = heart_scale

def pulse():
    global current_scale, pulse_dir, heart_id
    current_scale += pulse_dir * pulse_step
    if current_scale > pulse_max:
        current_scale = pulse_max
        pulse_dir = -1
    elif current_scale < pulse_min:
        current_scale = pulse_min
        pulse_dir = 1
    pts = heart_coords(heart_center[0], heart_center[1], current_scale)
    canvas.coords(heart_id, sum(pts, ()))  # flatten list of tuples
    root.after(45, pulse)

# ---------- Confetti (created when Yes is clicked) ----------
confetti = []
confetti_running = False

def spawn_confetti():
    global confetti
    confetti = []
    for _ in range(80):
        x = random.randint(0, 520)
        y = random.randint(-300, -10)
        size = random.randint(6, 12)
        dx = random.uniform(-1.2, 1.2)
        dy = random.uniform(1.6, 3.4)
        color = random.choice(["#FFD166", "#06D6A0", "#118AB2", "#EF476F", "#FFC0CB", "#B388EB"])
        item = canvas.create_rectangle(x, y, x+size, y+size, fill=color, outline="")
        confetti.append([item, dx, dy])
    animate_confetti()

def animate_confetti():
    global confetti_running
    confetti_running = True
    still = False
    for piece in confetti:
        item, dx, dy = piece
        canvas.move(item, dx, dy)
        coords = canvas.coords(item)
        # rotate a bit by changing dx randomly
        piece[1] += random.uniform(-0.05, 0.05)
        piece[2] += 0.02  # gravity
        if coords and coords[1] < 320:
            still = True
    if still:
        root.after(25, animate_confetti)
    else:
        confetti_running = False

# ---------- Message text ----------
label_frame = tk.Frame(root, bg="#FFF7F9")
label_frame.pack(pady=(10, 5))

prompt = tk.Label(
    label_frame,
    text=f"{crush_name}, will you be my girlfriend?",
    font=("Helvetica", 20, "bold"),
    bg="#FFF7F9",
    fg="#7B1FA2"
)
prompt.pack()

sub = tk.Label(
    label_frame,
    text="(Press a button — whatever your answer, thank you for reading ❤️)",
    font=("Helvetica", 10),
    bg="#FFF7F9",
    fg="#444444"
)
sub.pack(pady=(4,0))

# ---------- Button callbacks ----------
def on_yes():
    # Disable buttons to prevent repeated clicks
    yes_btn.config(state="disabled")
    no_btn.config(state="disabled")
    # Small pop-up
    messagebox.showinfo("Awww!", f"You clicked YES — send this to {crush_name} with ❤️")
    # Start confetti
    spawn_confetti()
    # Make a celebratory text on canvas
    canvas.create_text(260, 260, text="YAY! 💖", font=("Helvetica", 26, "bold"), fill="#D23B6E")

def on_no():
    yes_btn.config(state="disabled")
    no_btn.config(state="disabled")
    # Polite response
    messagebox.showinfo("Thanks", f"Thanks for reading. I respect your answer, {crush_name} 💜")
    canvas.create_text(260, 260, text="Thank you ❤", font=("Helvetica", 22, "bold"), fill="#6D6D6D")

# ---------- Buttons ----------
btn_frame = tk.Frame(root, bg="#FFF7F9")
btn_frame.pack(pady=(12, 8))

yes_btn = tk.Button(
    btn_frame, text="Yes 💖", font=("Helvetica", 14, "bold"),
    bg="#FF6B9A", fg="white", activebackground="#FF86B0",
    padx=20, pady=8, relief="ridge", bd=0, command=on_yes
)
yes_btn.grid(row=0, column=0, padx=12)

no_btn = tk.Button(
    btn_frame, text="No ☺️", font=("Helvetica", 14),
    bg="#E0E0E0", fg="#444444", activebackground="#DADADA",
    padx=20, pady=8, relief="ridge", bd=0, command=on_no
)
no_btn.grid(row=0, column=1, padx=12)

# Small footnote
note = tk.Label(root, text="Tip: Run this and show her — or send the file and ask her to open it 😊", bg="#FFF7F9", fg="#666666", font=("Helvetica", 9))
note.pack(side="bottom", pady=8)

# Start animations and mainloop
pulse()
root.mainloop()
