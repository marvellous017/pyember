# PyEmber - Island Widget
# The top-bar dashboard that persists on screen

import tkinter as tk
import time


class IslandWidget:
    """The 'Island' - a persistent top dashboard widget"""

    def __init__(self, root):
        self.root = root
        self.widgets = []
        self.drag_start_x = 0

        # Main Island Frame - stays at top of screen
        self.frame = tk.Frame(
            root,
            bg="#0b0d17",  # Ember dark theme
            height=50,
            relief=tk.FLAT,
            borderwidth=0
        )
        self.frame.pack(fill=tk.X, side=tk.TOP)
        self.frame.pack_propagate(False)  # Fix frame height

        # Window properties - always on top, borderless
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)  # Remove title bar/borders

        # --- Left: Brand label ---
        self.brand = tk.Label(
            self.frame,
            text="☰ PyEmber",
            fg="#c0caf5",
            bg="#0b0d17",
            font=("Segoe UI", 10, "bold"),
            anchor="w"
        )
        self.brand.pack(side=tk.LEFT, padx=10, pady=5)

        # --- Center: Date & Time ---
        self.time_lbl = tk.Label(
            self.frame,
            text="--:--:--",
            fg="#e0e0e0",
            bg="#0b0d17",
            font=("Segoe UI", 9)
        )
        self.time_lbl.pack(side=tk.LEFT, padx=(0, 20), pady=5)

        self.date_lbl = tk.Label(
            self.frame,
            text="-- -- --",
            fg="#565f89",
            bg="#0b0d17",
            font=("Segoe UI", 7)
        )
        self.date_lbl.pack(side=tk.LEFT, padx=(0, 20), pady=5)

        # Update time loop
        self.update_time()

        # --- Right: Spacer + Widgets ---
        self.spacer = tk.Label(self.frame, bg="#0b0d17")
        self.spacer.pack(side=tk.RIGHT, fill=tk.X, expand=True)

        # Close button
        self.close_btn = tk.Button(
            self.frame,
            text="✕",
            fg="#ff5555",
            bg="#0b0d17",
            font=("Segoe UI", 8, "bold"),
            borderwidth=0,
            command=self.close_island,
            cursor="hand2"
        )
        self.close_btn.pack(side=tk.RIGHT, padx=(0, 8), pady=5)

        # Minimize button
        self.min_btn = tk.Button(
            self.frame,
            text="—",
            fg="#ffdd55",
            bg="#0b0d17",
            font=("Segoe UI", 8, "bold"),
            borderwidth=0,
            command=self.minimize_island,
            cursor="hand2"
        )
        self.min_btn.pack(side=tk.RIGHT, padx=(0, 8), pady=5)

        # Drag support
        self.frame.bind("<Button-1>", self.start_drag)
        self.frame.bind("<B1-Motion>", self.drag)

        # Add default widgets
        self.add_default_widgets()

        print("Island Widget ready ✓")

    def update_time(self):
        t = time.strftime("%H:%M:%S")
        d = time.strftime("%Y-%m-%d %A")
        self.time_lbl.config(text=t)
        self.date_lbl.config(text=d)
        self.root.after(200, self.update_time)

    def start_drag(self, event):
        self.drag_start_x = event.x

    def drag(self, event):
        # Island fixed at top; could add drag logic here
        pass

    def close_island(self):
        self.root.quit()

    def minimize_island(self):
        """Minimize the island to taskbar"""
        try:
            print("Minimizing Island to taskbar...")
            self.root.iconify()
        except Exception as e:
            print(f"Minimize error: {e}")

    def add_default_widgets(self):
        """Add minimal default widgets to the Island"""
        # Now playing indicator
        wp = tk.Frame(self.frame, bg="#0b0d17")
        wp.pack(side=tk.RIGHT, padx=3, pady=3)
        tk.Label(wp, text="🎵", fg="#a3be8c", bg="#0b0d17", font=("Segoe UI", 7)).pack(side=tk.LEFT)

        # CPU monitor indicator
        cp = tk.Frame(self.frame, bg="#0b0d17")
        cp.pack(side=tk.RIGHT, padx=3, pady=3)
        tk.Label(cp, text="💻", fg="#ebcb8b", bg="#0b0d17", font=("Segoe UI", 7)).pack(side=tk.LEFT)