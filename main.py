import tkinter as tk
from tkinter import ttk
import random

# Create the main application window
root = tk.Tk()
root.title("Soccer Penalty Kick Simulator")
root.geometry("800x750")
root.configure(bg="#14251c")
root.resizable(False, False)

# Store game statistics
stats = {
    "attempts": 0,
    "goals": 0,
    "saves": 0,
    "misses": 0,
    "streak": 0
}

directions = ["Left", "Center", "Right"]

direction = tk.StringVar(value="Center")
power = tk.IntVar(value=75)
difficulty = tk.StringVar(value="Medium")


# Draw the soccer field and goal
def draw_field():
    canvas.delete("all")

    canvas.create_rectangle(
        0, 0, 740, 300, fill="#278344", outline=""
    )

    for x in range(100, 641, 60):
        canvas.create_line(
            x, 30, x, 160, fill="#a6c5ae"
        )

    for y in range(30, 161, 26):
        canvas.create_line(
            100, y, 640, y, fill="#a6c5ae"
        )

    canvas.create_rectangle(
        100, 30, 640, 160,
        outline="white", width=5
    )

    canvas.create_rectangle(
        55, 160, 685, 290,
        outline="white", width=2
    )

    canvas.create_line(
        280, 30, 280, 160, dash=(5, 5), fill="white"
    )

    canvas.create_line(
        460, 30, 460, 160, dash=(5, 5), fill="white"
    )

    for x, name in zip([190, 370, 550], directions):
        canvas.create_text(
            x, 15, text=name,
            fill="white", font=("Arial", 12, "bold")
        )

    canvas.create_oval(
        365, 250, 375, 260, fill="white"
    )

    draw_keeper(370)

    canvas.create_oval(
        357, 242, 383, 268,
        fill="white", outline="black", width=2,
        tags="ball"
    )


# Draw the goalkeeper
def draw_keeper(x):
    canvas.delete("keeper")

    canvas.create_oval(
        x - 12, 65, x + 12, 89,
        fill="#f4c28b", tags="keeper"
    )

    canvas.create_rectangle(
        x - 17, 89, x + 17, 125,
        fill="#ffb703", tags="keeper"
    )

    canvas.create_line(
        x - 17, 95, x - 38, 80,
        width=8, fill="#ffb703", tags="keeper"
    )

    canvas.create_line(
        x + 17, 95, x + 38, 80,
        width=8, fill="#ffb703", tags="keeper"
    )

    canvas.create_line(
        x - 8, 125, x - 20, 150,
        width=8, fill="black", tags="keeper"
    )

    canvas.create_line(
        x + 8, 125, x + 20, 150,
        width=8, fill="black", tags="keeper"
    )


# Update the statistics displayed on screen
def update_stats():
    attempts = stats["attempts"]

    accuracy = (
        stats["goals"] / attempts * 100
        if attempts > 0 else 0
    )

    stats_label.config(
        text=f"Attempts: {attempts}    "
             f"Goals: {stats['goals']}    "
             f"Saves: {stats['saves']}    "
             f"Misses: {stats['misses']}\n"
             f"Conversion Rate: {accuracy:.1f}%    "
             f"Streak: {stats['streak']}"
    )


# Simulate a penalty kick
def shoot():
    draw_field()

    selected = direction.get()
    shot_power = power.get()
    level = difficulty.get()

    stats["attempts"] += 1

    # Difficulty controls goalkeeper prediction
    prediction = {
        "Easy": 0.15,
        "Medium": 0.35,
        "Hard": 0.60
    }

    if random.random() < prediction[level]:
        keeper_direction = selected
    else:
        keeper_direction = random.choice(directions)

    positions = {
        "Left": 190,
        "Center": 370,
        "Right": 550
    }

    target_x = positions[selected]

    # Determine the chance of missing the goal
    if shot_power < 30:
        miss_chance = 0.40
    elif shot_power > 90:
        miss_chance = 0.35
    elif 60 <= shot_power <= 85:
        miss_chance = 0.05
    else:
        miss_chance = 0.15

    if random.random() < miss_chance:
        outcome = "Miss"
        target_y = 10

    elif keeper_direction == selected:
        outcome = "Save"
        target_y = 105

    else:
        outcome = "Goal"
        target_y = 55

    shoot_button.config(state="disabled")
    reset_button.config(state="disabled")

    result_label.config(
        text="Taking the penalty...",
        fg="white"
    )

    # Animate the ball moving toward the goal
    def animate(step=0):
        progress = step / 20

        x = 370 + (target_x - 370) * progress
        y = 255 + (target_y - 255) * progress

        canvas.coords(
            "ball", x - 10, y - 10, x + 10, y + 10
        )

        keeper_x = 370 + (
            positions[keeper_direction] - 370
        ) * progress

        draw_keeper(keeper_x)
        canvas.tag_raise("ball")

        if step < 20:
            root.after(25, animate, step + 1)
        else:
            finish_shot()

    # Display the result and learning feedback
    def finish_shot():
        if outcome == "Goal":
            stats["goals"] += 1
            stats["streak"] += 1

            result_label.config(
                text="GOAL! Excellent penalty!",
                fg="#5cff89"
            )

            feedback = (
                "You beat the goalkeeper with "
                "your shot placement."
            )

        elif outcome == "Save":
            stats["saves"] += 1
            stats["streak"] = 0

            result_label.config(
                text="SAVED! The goalkeeper read your shot.",
                fg="#ffca55"
            )

            feedback = (
                "Try changing your direction "
                "to become less predictable."
            )

        else:
            stats["misses"] += 1
            stats["streak"] = 0

            result_label.config(
                text="MISSED! Your shot went off target.",
                fg="#ff6666"
            )

            feedback = (
                "Try using between 60% and 85% power "
                "for better accuracy."
            )

        feedback_label.config(text=feedback)

        history.insert(
            0,
            f"{stats['attempts']}. {selected} | "
            f"{shot_power}% power | {outcome}"
        )

        update_stats()

        shoot_button.config(state="normal")
        reset_button.config(state="normal")

    animate()


# Reset the simulator
def reset():
    for key in stats:
        stats[key] = 0

    direction.set("Center")
    power.set(75)
    difficulty.set("Medium")

    history.delete(0, tk.END)

    result_label.config(
        text="Ready to take a penalty?",
        fg="white"
    )

    feedback_label.config(
        text="Choose your direction and shot power."
    )

    draw_field()
    update_stats()


# Application heading
tk.Label(
    root,
    text="PENALTY LAB",
    font=("Arial", 28, "bold"),
    bg="#14251c",
    fg="white"
).pack(pady=(10, 0))

tk.Label(
    root,
    text="Interactive Soccer Penalty Simulator",
    font=("Arial", 13),
    bg="#14251c",
    fg="#a6c5ae"
).pack(pady=5)

# Soccer field canvas
canvas = tk.Canvas(
    root, width=740, height=300,
    highlightthickness=0
)
canvas.pack(pady=5)

# Interactive controls
controls = tk.Frame(root, bg="#14251c")
controls.pack(pady=5)

tk.Label(
    controls, text="Shot Direction",
    bg="#14251c", fg="white"
).grid(row=0, column=0, padx=20)

tk.Label(
    controls, text="Shot Power",
    bg="#14251c", fg="white"
).grid(row=0, column=1, padx=20)

tk.Label(
    controls, text="Difficulty",
    bg="#14251c", fg="white"
).grid(row=0, column=2, padx=20)

ttk.Combobox(
    controls,
    textvariable=direction,
    values=directions,
    state="readonly",
    width=12
).grid(row=1, column=0)

tk.Scale(
    controls,
    from_=0, to=100,
    orient="horizontal",
    variable=power,
    length=220,
    bg="#14251c",
    fg="white",
    highlightthickness=0
).grid(row=1, column=1)

ttk.Combobox(
    controls,
    textvariable=difficulty,
    values=["Easy", "Medium", "Hard"],
    state="readonly",
    width=12
).grid(row=1, column=2)

# Action buttons
buttons = tk.Frame(root, bg="#14251c")
buttons.pack(pady=5)

shoot_button = ttk.Button(
    buttons, text="SHOOT PENALTY", command=shoot
)
shoot_button.pack(side="left", padx=10)

reset_button = ttk.Button(
    buttons, text="RESET", command=reset
)
reset_button.pack(side="left", padx=10)

# Results and educational feedback
result_label = tk.Label(
    root,
    text="Ready to take a penalty?",
    font=("Arial", 17, "bold"),
    bg="#14251c", fg="white"
)
result_label.pack(pady=5)

feedback_label = tk.Label(
    root,
    text="Choose your direction and shot power.",
    font=("Arial", 12),
    bg="#14251c", fg="#a6c5ae"
)
feedback_label.pack()

# Statistics dashboard
stats_label = tk.Label(
    root,
    font=("Arial", 13, "bold"),
    bg="#14251c", fg="white"
)
stats_label.pack(pady=8)

# Shot history
tk.Label(
    root, text="Shot History",
    font=("Arial", 12, "bold"),
    bg="#14251c", fg="white"
).pack()

history = tk.Listbox(
    root, width=65, height=4,
    bg="#203b2b", fg="white",
    font=("Arial", 11)
)
history.pack(pady=5)

draw_field()
update_stats()

# Start the application
root.mainloop()

