import random
import tkinter as tk

# --- Configuration ---
GRID_SIZE = 6
SQUARE_SIZE = 70
MIN_COOLDOWN_MS = 2000  # 2 seconds
MAX_COOLDOWN_MS = 6000  # 6 seconds

COLOR_COOLDOWN = "#2e2e38"
COLOR_READY = "#2ecc71"
COLOR_BG = "#1a1a22"


class CooldownGridApp:
    def __init__(self, root):
        self.root = root
        self.root.title("6x6 Cooldown Grid")
        self.root.configure(bg=COLOR_BG)
        self.root.resizable(False, False)

        self.score = 0
        self.score_label = tk.Label(
            root,
            text="Score: 0",
            font=("Segoe UI", 16, "bold"),
            fg="white",
            bg=COLOR_BG,
            pady=10,
        )
        self.score_label.pack()

        grid_frame = tk.Frame(root, bg=COLOR_BG, padx=12, pady=12)
        grid_frame.pack()

        self.buttons = []
        self.is_ready = []

        for r in range(GRID_SIZE):
            row_buttons = []
            row_ready = []
            for c in range(GRID_SIZE):
                # Use a Frame to enforce exact square pixel dimensions
                cell = tk.Frame(
                    grid_frame,
                    width=SQUARE_SIZE,
                    height=SQUARE_SIZE,
                    bg=COLOR_BG,
                )
                cell.pack_propagate(False)
                cell.grid(row=r, column=c, padx=4, pady=4)

                btn = tk.Button(
                    cell,
                    bg=COLOR_COOLDOWN,
                    activebackground=COLOR_COOLDOWN,
                    relief="flat",
                    bd=0,
                    command=lambda row=r, col=c: self.on_click(row, col),
                )
                btn.pack(fill="both", expand=True)

                row_buttons.append(btn)
                row_ready.append(False)

            self.buttons.append(row_buttons)
            self.is_ready.append(row_ready)

        # Start initial cooldowns for all squares
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                self.start_cooldown(r, c)

    def start_cooldown(self, r, c):
        self.is_ready[r][c] = False
        self.buttons[r][c].configure(
            bg=COLOR_COOLDOWN, activebackground=COLOR_COOLDOWN
        )
        delay = random.randint(MIN_COOLDOWN_MS, MAX_COOLDOWN_MS)
        self.root.after(delay, lambda: self.make_ready(r, c))

    def make_ready(self, r, c):
        self.is_ready[r][c] = True
        self.buttons[r][c].configure(
            bg=COLOR_READY, activebackground="#27ae60"
        )

    def on_click(self, r, c):
        if self.is_ready[r][c]:
            self.score += 1
            self.score_label.configure(text=f"Score: {self.score}")
            self.start_cooldown(r, c)


if __name__ == "__main__":
    root = tk.Tk()
    app = CooldownGridApp(root)
    root.mainloop()