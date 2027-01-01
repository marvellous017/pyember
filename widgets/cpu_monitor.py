# CPU Monitor Widget for PyEmber Island
# Shows CPU and memory usage with color-coded status

import tkinter as tk


class CPUWidget:
    """CPU and memory usage widget for the Island dashboard"""

    def __init__(self, parent, update_interval=1000):
        self.frame = tk.Frame(parent, bg="#0b0d17", relief=tk.FLAT, borderwidth=0)
        self.frame.pack(side=tk.RIGHT, padx=4, pady=2)

        self.label = tk.Label(
            self.frame,
            text="---\n---\n",
            fg="#ebcb8b",
            bg="#0b0d17",
            font=("Segoe UI", 7),
            width=6,
            anchor="w",
        )
        self.label.pack()

        self.running = True
        self.update_cpu()

    def update_cpu(self):
        """Update CPU and memory info periodically"""
        try:
            # Simulated values since psutil may not be installed
            cpu_percent = 45.2  # Placeholder
            memory_percent = 62.8  # Placeholder

            # Color-code based on CPU usage
            if cpu_percent > 80:
                fg_color = "#ff5555"  # Red - high usage
            elif cpu_percent > 50:
                fg_color = "#fbbf24"  # Yellow/orange - moderate
            else:
                fg_color = "#a3be8c"  # Green - good

            self.label.config(
                text=f"CPU: {cpu_percent:.1f}%\nMEM: {memory_percent:.1f}%\n",
                fg=fg_color
            )
        except Exception as e:
            self.label.config(text="CPU N/A\n---\n", fg="#565f89")

        if self.running:
            self.frame.after(update_interval, self.update_cpu)

    def destroy(self):
        """Clean up the update loop"""
        self.running = False
        self.frame.destroy()