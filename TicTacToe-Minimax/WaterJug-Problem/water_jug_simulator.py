import tkinter as tk
from collections import deque

JUG_A = 4
JUG_B = 3



def water_jug_bfs():
    start = (0, 0)
    queue = deque()
    queue.append((start, []))
    visited = set()

    while queue:
        (x, y), path = queue.popleft()

        if x == 2:
            return path + [((x, y), "GOAL STATE REACHED\nJug A contains exactly 2 liters")]

        if (x, y) in visited:
            continue
        visited.add((x, y))

        rules = []

        if x < 4:
            rules.append(((4, y),
                "(x, y) if x < 4 → (4, y)\nFill the 4-liter jug"))

        if y < 3:
            rules.append(((x, 3),
                "(x, y) if y < 3 → (x, 3)\nFill the 3-liter jug"))

        if x > 0:
            rules.append(((0, y),
                "(x, y) if x > 0 → (0, y)\nEmpty the 4-liter jug"))

        if y > 0:
            rules.append(((x, 0),
                "(x, y) if y > 0 → (x, 0)\nEmpty the 3-liter jug"))

        if x > 0 and y < 3:
            d = min(x, 3 - y)
            rules.append(((x - d, y + d),
                "(x, y) if x > 0 and y < 3 → (x-d, y+d)\nPour water from 4L jug to 3L jug"))

        if y > 0 and x < 4:
            d = min(y, 4 - x)
            rules.append(((x + d, y - d),
                "(x, y) if y > 0 and x < 4 → (x+d, y-d)\nPour water from 3L jug to 4L jug"))

        for state, rule in rules:
            if state not in visited:
                queue.append((state, path + [((x, y), rule)]))



class WaterJugSimulator:
    def __init__(self, steps):
        self.steps = steps #full solution path returned by BFS
        self.step = 0

        self.root = tk.Tk() #Creates main window.
        self.root.title("Water Jug Problem - Production Rule Based Simulator")
        self.root.geometry("860x560") #for window size

        # -------- HEADING --------
        tk.Label(
            self.root,
            text="WATER JUG PROBLEM",
            font=("Arial", 20, "bold"),
            fg="darkviolet"
        ).pack(pady=15)

        # -------- MAIN FRAME (MARGIN) --------
        self.frame = tk.Frame(self.root, padx=20, pady=10)
        self.frame.pack()

        # -------- CANVAS --------
        self.canvas = tk.Canvas(
            self.frame,
            width=760,
            height=300,
            bg="white",
            highlightthickness=2,
            highlightbackground="black"
        )
        self.canvas.pack(pady=10)

        # -------- RULE DISPLAY --------
        self.rule_box = tk.Label(
            self.frame,
            font=("Consolas", 12),
            justify="left",
            fg="darkblue",
            wraplength=740
        )
        self.rule_box.pack(pady=15)

        self.draw_jugs()
        self.animate_step()

        self.root.mainloop()

    def draw_jugs(self):
        # Jug A (4L)
        self.canvas.create_line(180, 60, 180, 260, width=3)
        self.canvas.create_line(240, 60, 240, 260, width=3)
        self.canvas.create_line(180, 260, 240, 260, width=3)
        self.canvas.create_text(210, 280, text="Jug A (4 Liters)", font=("Arial", 11, "bold"))

        # Jug B (3L)
        self.canvas.create_line(460, 80, 460, 260, width=3)
        self.canvas.create_line(520, 80, 520, 260, width=3)
        self.canvas.create_line(460, 260, 520, 260, width=3)
        self.canvas.create_text(490, 280, text="Jug B (3 Liters)", font=("Arial", 11, "bold"))

    def animate_step(self):
        if self.step >= len(self.steps):
            return

        (x, y), rule = self.steps[self.step]

        self.canvas.delete("water")

        a_height = (x / JUG_A) * 200
        b_height = (y / JUG_B) * 180

        # Water in Jug A
        self.canvas.create_rectangle(
            182, 260 - a_height, 238, 260,
            fill="skyblue", tags="water"
        )

        # Water in Jug B
        self.canvas.create_rectangle(
            462, 260 - b_height, 518, 260,
            fill="skyblue", tags="water"
        )

        # 🔥 PRODUCTION RULE (MANDATORY & DISPLAYED)
        self.rule_box.config(
            text=(
                f"STEP {self.step + 1}\n"
                f"Current State : ({x}, {y})\n\n"
                f"Production Rule Applied:\n{rule}"
            )
        )

        self.step += 1

        # ⏱️ Slow, explainable animation (3 seconds per step)
        self.root.after(3000, self.animate_step)


# ---------- RUN ----------
solution = water_jug_bfs()
WaterJugSimulator(solution)
